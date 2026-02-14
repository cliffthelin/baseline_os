"""
Hardware Compatibility Screen

UI for tracking hardware/boot configuration compatibility with
Multi-GPU focus. Allows user to select key hardware to focus on
and provides AI-assisted troubleshooting.
"""

from textual.app import ComposeResult
from textual.widgets import (
    Static, Label, Button, DataTable, TabbedContent, TabPane,
    Checkbox, ListView, ListItem, TextArea, Rule
)
from textual.containers import Container, Vertical, Horizontal, VerticalScroll
from textual.screen import Screen
from textual.binding import Binding
import os
import threading
import json
from lib.hardware_diagnostics import HardwareDiagnostics


class HardwareDetailScreen(Screen):
    """
    Modal screen for detailed hardware diagnostics.
    """
    CSS = """
    HardwareDetailScreen {
        align: center middle;
        background: $background 80%;
    }
    
    #dialog {
        width: 90%;
        height: 90%;
        background: $surface;
        border: solid $primary;
        padding: 1;
    }
    
    #diag-title {
        text-align: center;
        text-style: bold;
        background: $primary-background;
        padding: 1;
    }
    
    .diag-section {
        margin: 1 0;
        border-bottom: solid $primary-background;
    }
    
    .diag-label {
        color: $accent;
        text-style: bold;
    }
    
    TextArea {
        height: 100%;
        border: none;
    }
    """
    
    def __init__(self, component: dict):
        super().__init__()
        self.component = component
        self.diagnostics = HardwareDiagnostics()
        
    def compose(self) -> ComposeResult:
        with Vertical(id="dialog"):
            yield Label(f"🔍 Diagnostic Analysis: {self.component.get('name', 'Unknown')}", id="diag-title")
            yield Label("Gathering deep system data...", id="status-lbl")
            yield TextArea(id="diag-output", read_only=True)
            with Horizontal(classes="action-bar"):
                yield Button("Close", id="btn-close", variant="primary")
                yield Button("Re-run Diagnostics", id="btn-rerun")

    def on_mount(self):
        threading.Thread(target=self._run_diagnostics, daemon=True).start()

    def _run_diagnostics(self):
        output = []
        comp = self.component
        
        # 1. Basic Info
        output.append("=== Basic Information ===")
        output.append(json.dumps(comp, indent=2))
        output.append("")
        
        # 2. PCI Resources (if applicable)
        pci_id = comp.get("pci_id")
        if not pci_id and "PCI" in str(comp):
             # Try to extract PCI ID from name if not explicit
             import re
             match = re.search(r"([0-9a-f]{2}:[0-9a-f]{2}\.[0-9])", str(comp))
             if match: pci_id = match.group(1)

        if pci_id:
            try:
                self.call_from_thread(self._update_status, f"Analyzing PCI Bus {pci_id}...")
                pci_data = self.diagnostics.get_pci_details(pci_id)
                output.append("=== PCI Resource Analysis ===")
                output.append(f"IRQ: {pci_data.get('irq', 'None')}")
                output.append("Kernel Driver: " + str(pci_data.get('kernel_driver')))
                output.append("Kernel Modules: " + ", ".join(pci_data.get('kernel_modules', [])))
                output.append(f"NUMA Node: {pci_data.get('numa_node', '0')}")
                
                output.append("\nMemory Regions:")
                for mem in pci_data.get('memory', []):
                    output.append(f"  {mem['address']} ({mem['size']}) {' '.join(mem['flags'])}")
                
                output.append("\nI/O Ports:")
                for io in pci_data.get('io_ports', []):
                    output.append(f"  {io['address']} ({io['size']})")
                
                output.append("\nCapabilities:")
                for cap in pci_data.get('capabilities', []):
                    output.append(f"  [{cap['offset']}] {cap['name']}")
                output.append("")
            except Exception as e:
                output.append(f"PCI Analysis Error: {e}\n")

        # 3. Driver Analysis
        driver = comp.get("driver") or pci_data.get("kernel_driver") if 'pci_data' in locals() else None
        if driver and driver != "unknown":
            try:
                self.call_from_thread(self._update_status, f"Analyzing Driver {driver}...")
                mod_info = self.diagnostics.get_driver_info(driver)
                output.append(f"=== Kernel Module: {driver} ===")
                output.append(f"Version: {mod_info.get('version', 'N/A')}")
                output.append(f"Description: {mod_info.get('description', '')}")
                output.append(f"License: {mod_info.get('license', '')}")
                output.append(f"File: {mod_info.get('filename', '')}")
                
                if mod_info.get("parameters"):
                    output.append("\nModule Parameters:")
                    for k, v in mod_info.get("parameters", {}).items():
                        output.append(f"  {k}: {v}")
                output.append("")
            except Exception as e:
                output.append(f"Driver Analysis Error: {e}\n")

        # 4. Type Specific
        ctype = comp.get("type", "").lower()
        
        # Network
        if ctype == "network" or "eth" in comp.get("name", "") or "wlan" in comp.get("name", ""):
            # Find interface name
            iface = None
            if "details" in comp and "IF-1" in str(comp["details"]):
                # Clean extract from inxi details
                # "IF-1": "wlan0 state: up ..."
                val = str(comp["details"].get("IF-1", ""))
                iface = val.split()[0]
                
            if iface:
                self.call_from_thread(self._update_status, f"Testing Network {iface}...")
                net_diag = self.diagnostics.diagnose_network_interface(iface)
                output.append(f"=== Network Diagnostics ({iface}) ===")
                output.append(f"Link Detected: {net_diag.get('link_detected')}")
                output.append(f"Speed: {net_diag.get('speed')}")
                output.append(f"Duplex: {net_diag.get('duplex')}")
                output.append(f"Firmware: {net_diag.get('firmware')}")
                output.append("")

        # Drive
        if ctype == "drive" or "/dev/" in comp.get("name", ""):
            dev_name = comp.get("name", "").split(":")[0].strip() # "/dev/sda"
            self.call_from_thread(self._update_status, f"Scanning Drive {dev_name}...")
            drive_diag = self.diagnostics.diagnose_storage_device(dev_name)
            output.append(f"=== Storage Health ({dev_name}) ===")
            output.append(f"Health Status: {drive_diag.get('health')}")
            output.append(f"Temp: {drive_diag.get('temperature')}")
            output.append(f"Power On Hours: {drive_diag.get('power_on_hours')}")
            if drive_diag.get("attributes"):
                output.append("\nCritical Attributes:")
                for attr in drive_diag.get("attributes", []):
                    output.append(f"  {attr}")
            output.append("")

        self.call_from_thread(self._update_ui, "\\n".join(output))

    def _update_status(self, msg):
        self.query_one("#status-lbl", Label).update(msg)

    def _update_ui(self, text):
        self.query_one("#diag-output", TextArea).load_text(text)
        self.query_one("#status-lbl", Label).update("Analysis Complete.")

    def on_button_pressed(self, event):
        if event.button.id == "btn-close":
            self.app.pop_screen()
        elif event.button.id == "btn-rerun":
            self.query_one("#diag-output", TextArea).load_text("")
            threading.Thread(target=self._run_diagnostics, daemon=True).start()



class HwCompatScreen(Screen):
    """
    Hardware Boot Compatibility Tracker with Multi-GPU focus.
    
    Tabs:
    1. GPU Focus - Select key GPUs, see conflicts, get AI help
    2. Full Hardware - All detected hardware with filters
    3. Driver History - Timeline of driver changes
    4. Boot Snapshots - Save/restore working configs
    """
    
    BINDINGS = [
        ("escape", "back", "Back"),
        ("r", "refresh", "Refresh"),
    ]
    
    CSS = """
    HwCompatScreen {
        background: $surface;
    }
    
    .header {
        background: $primary-background;
        color: $text;
        text-align: center;
        text-style: bold;
        padding: 1;
        height: 3;
    }
    
    .section-title {
        color: $primary;
        text-style: bold;
        padding: 1 0 0 1;
    }
    
    .gpu-card {
        border: solid $primary-background;
        padding: 1;
        margin: 1;
        height: auto;
    }
    
    .gpu-card-critical {
        border: solid $error;
        background: $error 10%;
    }
    
    .gpu-card-warning {
        border: solid $warning;
        background: $warning 10%;
    }
    
    .gpu-card-ok {
        border: solid $success;
        background: $success 10%;
    }
    
    .conflict-box {
        background: $error 20%;
        border: solid $error;
        padding: 1;
        margin: 1;
    }
    
    .fix-box {
        background: $primary 10%;
        border: solid $primary;
        padding: 1;
        margin: 1;
    }
    
    .log-area {
        height: 10;
        border: solid $primary-background;
        margin: 1;
    }
    
    .action-bar {
        height: 3;
        padding: 0 1;
        dock: bottom;
        background: $surface;
    }
    
    DataTable {
        height: 15;
        margin: 1;
    }
    
    .filter-row {
        height: 3;
        padding: 0 1;
    }
    
    #focus-list {
        height: 12;
        border: solid $primary-background;
        margin: 1;
    }
    
    .ai-panel {
        border: solid $accent;
        padding: 1;
        margin: 1;
        min-height: 8;
    }
    
    .ai-panel-title {
        color: $accent;
        text-style: bold;
    }
    """
    
    def __init__(self):
        super().__init__()
        self._selected_focus_hw = set()
        self._gpus = []
        self._conflicts = []
        self._suggestions = []
        self._hardware_map = {} # Map row keys to component data

    
    def compose(self) -> ComposeResult:
        yield Label("🎮 HARDWARE BOOT COMPATIBILITY", classes="header")
        
        with TabbedContent():
            # Tab 1: GPU Focus (most important)
            with TabPane("🎮 GPU Focus", id="tab-gpu"):
                yield Label("Select GPUs to Focus On", classes="section-title")
                yield Label("[dim]Check the GPUs you want to ensure work together[/]")
                
                with VerticalScroll(id="gpu-list-container"):
                    yield Label("⏳ Detecting GPUs...", id="lbl-gpu-loading")
                
                yield Rule()
                yield Label("⚠️ Detected Issues", classes="section-title")
                with Vertical(id="conflicts-container"):
                    yield Label("Scanning...", id="lbl-conflicts")
                
                yield Rule()
                yield Label("🔧 Suggested Fixes", classes="section-title")
                with Vertical(id="fixes-container"):
                    yield Label("Analyzing...", id="lbl-fixes")
                
                yield Rule()
                yield Label("🤖 AI Assistance", classes="ai-panel-title")
                with Vertical(id="ai-panel", classes="ai-panel"):
                    yield Label("Select GPUs above to get AI-powered troubleshooting assistance.", id="lbl-ai-help")
                    yield Button("🤖 Ask AI for Help", id="btn-ai-help", variant="success")
            
            # Tab 2: Full Hardware View
            with TabPane("🖥️ Full Hardware", id="tab-hw"):
                yield Label("All Detected Hardware", classes="section-title")
                with Horizontal(classes="filter-row"):
                    yield Checkbox("GPUs", id="chk-filter-gpu", value=True)
                    yield Checkbox("Drives", id="chk-filter-drive", value=True)
                    yield Checkbox("Network", id="chk-filter-net", value=True)
                     yield Checkbox("CPU/Memory", id="chk-filter-cpu", value=True)
                     yield Button("Refresh", id="btn-refresh-hw", variant="primary")
                
                yield Label("[dim]Select a row to view deep diagnostics (IRQ, Ports, Drivers)[/]")
                yield DataTable(id="hw-table", cursor_type="row")
            
            # Tab 3: Driver History
            with TabPane("📜 Driver History", id="tab-drivers"):
                yield Label("Driver Change Timeline", classes="section-title")
                with Horizontal(classes="filter-row"):
                    yield Checkbox("GPU Only", id="chk-filter-gpu-only", value=True)
                    yield Checkbox("Show All", id="chk-filter-all", value=False)
                    yield Button("Record Current", id="btn-record-drivers", variant="primary")
                
                yield DataTable(id="driver-table")
                
                yield Label("", id="lbl-driver-detail")
            
            # Tab 4: Boot Snapshots
            with TabPane("📸 Snapshots", id="tab-snap"):
                yield Label("Working Configuration Snapshots", classes="section-title")
                yield Label("[dim]Save your working GPU/driver configs to restore later[/]")
                
                yield DataTable(id="snap-table")
                
                with Horizontal(classes="filter-row"):
                    yield Button("📸 Save Current Config", id="btn-save-snap", variant="success")
                    yield Button("🔄 Restore Selected", id="btn-restore-snap", variant="warning")
                    yield Button("🗑️ Delete", id="btn-delete-snap", variant="error")
        
        with Horizontal(classes="action-bar"):
            yield Button("← Back", id="btn-back")
            yield Button("🔄 Refresh All", id="btn-refresh-all", variant="primary")
            yield Button("📋 Export Log", id="btn-export")
    
    def on_mount(self):
        """Initialize data on mount."""
        # Start GPU data load
        threading.Thread(target=self._load_gpu_data, daemon=True).start()
        # Start Full Hardware data load (independent)
        threading.Thread(target=self._load_hardware_data_bg, daemon=True).start()
        
        self._setup_tables()
    
    def _setup_tables(self):
        """Initialize DataTables."""
        # Hardware table
        hw_table = self.query_one("#hw-table", DataTable)
        hw_table.add_columns("✓", "Type", "Name", "Driver", "Status")
        
        # Driver history table
        driver_table = self.query_one("#driver-table", DataTable)
        driver_table.add_columns("Time", "Device", "Old Driver", "New Driver", "Kernel")
        
        # Snapshots table
        snap_table = self.query_one("#snap-table", DataTable)
        snap_table.add_columns("Name", "Date", "Config", "GPUs")
    
    def _load_gpu_data(self):
        """Load GPU data in background thread."""
        try:
            from lib.hw_boot_compat import MultiGPUResolver, DriverHistoryTracker
            
            resolver = MultiGPUResolver()
            
            # Detect GPUs
            self._gpus = resolver.detect_gpus()
            
            # Detect conflicts
            self._conflicts = resolver.get_driver_conflicts()
            
            # Get suggestions
            self._suggestions = resolver.suggest_fixes()
            
            # Record current driver state
            tracker = DriverHistoryTracker()
            tracker.record_current_state()
            
            # Update UI
            self.call_from_thread(self._render_gpu_panel)
            self.call_from_thread(self._render_conflicts)
            self.call_from_thread(self._render_suggestions)
            # Hardware table loaded separately
            self.call_from_thread(self._load_driver_history)
            self.call_from_thread(self._load_snapshots)
            
        except ImportError as e:
            self.call_from_thread(self.notify, f"Missing library: {e}", severity="error")
        except Exception as e:
            import traceback
            traceback.print_exc()
            self.call_from_thread(self.notify, f"Error loading data: {e}", severity="error")
            # Clear running indicators
            self.call_from_thread(self.query_one("#lbl-gpu-loading", Label).update, f"❌ Error: {str(e)}")
    
    def _render_gpu_panel(self):
        """Render the GPU selection panel."""
        container = self.query_one("#gpu-list-container")
        container.remove_children()
        
        if not self._gpus:
            container.mount(Label("❌ No GPUs detected"))
            return
        
        for i, gpu in enumerate(self._gpus):
            vendor = gpu.get("vendor", "Unknown")
            name = gpu.get("name", "Unknown GPU")
            driver = gpu.get("driver", "no driver")
            pci_id = gpu.get("pci_id", "")
            
            # Determine card status
            status_class = "gpu-card"
            status_icon = "✅"
            
            if not driver or driver == "":
                status_class += " gpu-card-critical"
                status_icon = "❌"
            elif self._has_gpu_conflict(pci_id, driver):
                status_class += " gpu-card-warning"
                status_icon = "⚠️"
            else:
                status_class += " gpu-card-ok"
            
            # Vendor icon
            vendor_icon = "🎮"
            if vendor == "NVIDIA":
                vendor_icon = "🟢"  # NVIDIA green
            elif vendor == "AMD":
                vendor_icon = "🔴"  # AMD red
            elif vendor == "Intel":
                vendor_icon = "🔵"  # Intel blue
            
            card = Vertical(classes=status_class, id=f"gpu-card-{i}")
            with card:
                card.mount(Horizontal(
                    Checkbox(f"{vendor_icon} {name}", id=f"chk-gpu-{i}", value=False),
                ))
                card.mount(Label(f"[dim]Driver: {driver or 'NONE'} | PCI: {pci_id}[/]"))
                
                # Special notes for known configurations
                if vendor == "NVIDIA" and "Tesla" in name:
                    card.mount(Label("[yellow]ℹ️ Headless compute GPU - may need separate driver config[/]"))
                elif vendor == "NVIDIA" and "RTX" in name:
                    card.mount(Label("[green]ℹ️ Display GPU - primary render candidate[/]"))
                elif vendor == "AMD" and driver == "amdgpu":
                    card.mount(Label("[blue]ℹ️ iGPU detected - can be used for display offload[/]"))
            
            container.mount(card)
    
    def _has_gpu_conflict(self, pci_id: str, driver: str) -> bool:
        """Check if a GPU has a conflict."""
        for conflict in self._conflicts:
            if conflict.get("pci_id") == pci_id:
                return True
            if driver in conflict.get("drivers", []):
                return True
        return False
    
    def _render_conflicts(self):
        """Render detected conflicts."""
        container = self.query_one("#conflicts-container")
        container.remove_children()
        
        if not self._conflicts:
            container.mount(Label("✅ [green]No driver conflicts detected[/]"))
            return
        
        for conflict in self._conflicts:
            severity = conflict.get("severity", "warning")
            message = conflict.get("message", "Unknown issue")
            conf_type = conflict.get("conflict_type", "")
            
            icon = "🔴" if severity == "critical" else "🟡"
            
            box = Vertical(classes="conflict-box")
            box.mount(Label(f"{icon} [bold]{conf_type.upper()}[/]"))
            box.mount(Label(message))
            
            if conflict.get("drivers"):
                box.mount(Label(f"[dim]Drivers: {', '.join(conflict['drivers'])}[/]"))
            
            container.mount(box)
    
    def _render_suggestions(self):
        """Render fix suggestions."""
        container = self.query_one("#fixes-container")
        container.remove_children()
        
        if not self._suggestions:
            container.mount(Label("✅ [green]No fixes needed[/]"))
            return
        
        for i, suggestion in enumerate(self._suggestions):
            issue = suggestion.get("issue", "")
            fix = suggestion.get("fix", "")
            commands = suggestion.get("commands", [])
            priority = suggestion.get("priority", "low")
            
            priority_icon = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🔵"}.get(priority, "⚪")
            
            box = Vertical(classes="fix-box", id=f"fix-{i}")
            box.mount(Label(f"{priority_icon} [bold]{issue}[/]"))
            box.mount(Label(f"💡 {fix}"))
            
            if commands:
                cmd_text = "\n".join(f"  $ {c}" for c in commands[:3])
                box.mount(Label(f"[dim]{cmd_text}[/]"))
                box.mount(Button("📋 Copy Commands", id=f"btn-copy-fix-{i}", variant="default"))
            
            container.mount(box)
    
    def _load_hardware_data_bg(self):
        """Load hardware data in background."""
        try:
            from lib.hw_boot_compat import HardwareBootCompatTracker
            tracker = HardwareBootCompatTracker()
            components = tracker.get_hardware_components()
            self.call_from_thread(self._render_hardware_table, components)
        except Exception as e:
            self.call_from_thread(self.notify, f"Error loading hardware: {e}", severity="error")

    def _render_hardware_table(self, components):
        """Render hardware table on UI thread."""
        table = self.query_one("#hw-table", DataTable)
        table.clear()
        
        for comp in components:
            hw_type = comp.get("type", "")
            name = comp.get("name", "")[:50]
            driver = comp.get("driver", "")
            
            # Status based on type
            status = "✅"
            if hw_type == "GPU":
                if not driver:
                    status = "❌ No driver"
                elif self._has_gpu_conflict(comp.get("pci_id", ""), driver):
                    status = "⚠️ Conflict"
            
            
            # Store in map for details view
            row_key = f"row_{len(self._hardware_map)}"
            self._hardware_map[row_key] = comp
            table.add_row("☐", hw_type, name, driver, status, key=row_key)

    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        """Show details when a row is selected."""
        if event.data_table.id == "hw-table":
            key = event.row_key.value
            if key in self._hardware_map:
                comp = self._hardware_map[key]
                self.app.push_screen(HardwareDetailScreen(comp))

    
    def _load_driver_history(self):
        """Load driver change history."""
        from lib.hw_boot_compat import DriverHistoryTracker
        
        table = self.query_one("#driver-table", DataTable)
        table.clear()
        
        tracker = DriverHistoryTracker()
        history = tracker.get_driver_history()
        
        if not history:
            table.add_row("-", "No history recorded", "-", "-", "-")
            return
        
        for event in history[:20]:  # Last 20 events
            timestamp = event.get("timestamp", "")[:16]  # Trim to date+time
            device = event.get("device_name", "")[:30]
            old_driver = event.get("old_driver", "")
            new_driver = event.get("new_driver", "")
            kernel = event.get("kernel", "")[:20]
            
            table.add_row(timestamp, device, old_driver, new_driver, kernel)
    
    def _load_snapshots(self):
        """Load saved snapshots."""
        from lib.hw_boot_compat import HardwareBootCompatTracker
        
        table = self.query_one("#snap-table", DataTable)
        table.clear()
        
        tracker = HardwareBootCompatTracker()
        snapshots = tracker.list_snapshots()
        
        if not snapshots:
            table.add_row("-", "No snapshots saved", "-", "-")
            return
        
        for snap in snapshots[:10]:
            name = snap.get("name", "")
            timestamp = snap.get("timestamp", "")[:10]
            config = snap.get("config_id", "")
            
            table.add_row(name, timestamp, config, "...")
    
    def _get_ai_context(self) -> str:
        """Build context for AI assistance."""
        context = "Multi-GPU System Analysis:\n\n"
        
        # GPUs
        context += "=== Detected GPUs ===\n"
        for gpu in self._gpus:
            context += f"- {gpu.get('name', 'Unknown')}\n"
            context += f"  PCI: {gpu.get('pci_id', '')}\n"
            context += f"  Driver: {gpu.get('driver', 'NONE')}\n"
            context += f"  Vendor: {gpu.get('vendor', '')}\n\n"
        
        # Conflicts
        if self._conflicts:
            context += "=== Detected Conflicts ===\n"
            for conflict in self._conflicts:
                context += f"- {conflict.get('message', '')}\n"
        
        # Focus selection
        if self._selected_focus_hw:
            context += "\n=== User Focus Hardware ===\n"
            context += f"Selected GPUs: {', '.join(self._selected_focus_hw)}\n"
        
        context += "\n=== User's Setup ===\n"
        context += "AMD iGPU + NVIDIA RTX 3070 (display) + NVIDIA Tesla P40 (compute)\n"
        context += "Issue: Multiple GPUs not all loading or showing driver conflicts.\n"
        
        return context
    
    def on_button_pressed(self, event: Button.Pressed):
        """Handle button presses."""
        btn_id = event.button.id
        
        if btn_id == "btn-back":
            self.app.pop_screen()
        
        elif btn_id == "btn-refresh-all":
            self.notify("Refreshing hardware detection...")
            threading.Thread(target=self._load_gpu_data, daemon=True).start()
        
        elif btn_id == "btn-ai-help":
            self._request_ai_help()
        
        elif btn_id == "btn-save-snap":
            self._save_snapshot()
        
        elif btn_id == "btn-record-drivers":
            self._record_drivers()
        
        elif btn_id and btn_id.startswith("btn-copy-fix-"):
            idx = int(btn_id.replace("btn-copy-fix-", ""))
            self._copy_fix_commands(idx)
    
    def on_checkbox_changed(self, event: Checkbox.Changed):
        """Track GPU focus selections."""
        chk_id = event.checkbox.id
        
        if chk_id and chk_id.startswith("chk-gpu-"):
            idx = chk_id.replace("chk-gpu-", "")
            
            if event.value:
                self._selected_focus_hw.add(f"gpu_{idx}")
            else:
                self._selected_focus_hw.discard(f"gpu_{idx}")
            
            # Update AI panel with selection
            self._update_ai_panel()
    
    def _update_ai_panel(self):
        """Update AI panel based on selection."""
        lbl = self.query_one("#lbl-ai-help", Label)
        
        if not self._selected_focus_hw:
            lbl.update("Select GPUs above to get AI-powered troubleshooting assistance.")
            return
        
        selected_names = []
        for hw_id in self._selected_focus_hw:
            if hw_id.startswith("gpu_"):
                idx = int(hw_id.replace("gpu_", ""))
                if idx < len(self._gpus):
                    selected_names.append(self._gpus[idx].get("name", "Unknown"))
        
        lbl.update(f"🎯 Focus: {', '.join(selected_names)}\n\nClick 'Ask AI for Help' to get specific troubleshooting for these GPUs.")
    
    def _request_ai_help(self):
        """Request AI assistance for the selected hardware."""
        context = self._get_ai_context()
        
        prompt = f"""I have a multi-GPU system with hardware conflicts. Please analyze and provide:

1. Why these GPUs might not load together
2. Specific driver configuration needed
3. Kernel parameters to try
4. Boot order considerations
5. BIOS settings to check

{context}

Focus especially on:
- Making the AMD iGPU work with dual NVIDIA cards
- Ensuring both NVIDIA cards (RTX 3070 display + Tesla P40 compute) load with the same driver
- Any blacklist or module loading order issues
"""
        
        # Send to AI chat
        try:
            from lib.gemini_client import GeminiClient
            
            self.notify("Consulting AI for Multi-GPU troubleshooting...")
            
            # Store prompt and redirect to AI chat
            # For now, show in panel
            threading.Thread(
                target=self._fetch_ai_response, 
                args=(prompt,), 
                daemon=True
            ).start()
            
        except Exception as e:
            self.notify(f"AI unavailable: {e}", severity="error")
    
    def _fetch_ai_response(self, prompt: str):
        """Fetch AI response in background."""
        from lib.gemini_client import GeminiClient
        
        try:
            client = GeminiClient()
            response = client.generate_content(prompt)
            self.call_from_thread(self._show_ai_response, response)
        except Exception as e:
            self.call_from_thread(
                self.notify, 
                f"AI error: {e}", 
                severity="error"
            )
    
    def _show_ai_response(self, response: str):
        """Display AI response."""
        panel = self.query_one("#ai-panel", Vertical)
        
        # Clear and update
        lbl = self.query_one("#lbl-ai-help", Label)
        
        # Truncate for display
        if len(response) > 2000:
            response = response[:2000] + "\n\n[dim]... (truncated - view in AI Terminal for full response)[/]"
        
        lbl.update(f"🤖 AI Analysis:\n\n{response}")
    
    def _save_snapshot(self):
        """Save current configuration as snapshot."""
        from lib.hw_boot_compat import HardwareBootCompatTracker
        
        tracker = HardwareBootCompatTracker()
        
        # Get selected hardware
        hw_ids = list(self._selected_focus_hw) if self._selected_focus_hw else ["all"]
        
        filename = tracker.snapshot_working_config(
            config_id="current",
            hardware_ids=hw_ids,
            name=None  # Auto-generate name
        )
        
        if filename:
            self.notify(f"Snapshot saved: {filename}")
            self._load_snapshots()
        else:
            self.notify("Failed to save snapshot", severity="error")
    
    def _record_drivers(self):
        """Record current driver state."""
        from lib.hw_boot_compat import DriverHistoryTracker
        
        tracker = DriverHistoryTracker()
        tracker.record_current_state()
        
        self.notify("Driver state recorded")
        self._load_driver_history()
    
    def _copy_fix_commands(self, idx: int):
        """Copy fix commands to clipboard."""
        if idx < len(self._suggestions):
            commands = self._suggestions[idx].get("commands", [])
            cmd_text = "\n".join(commands)
            
            # Try to copy to clipboard
            try:
                import subprocess
                process = subprocess.Popen(
                    ['xclip', '-selection', 'clipboard'],
                    stdin=subprocess.PIPE
                )
                process.communicate(cmd_text.encode())
                self.notify("Commands copied to clipboard")
            except:
                self.notify(f"Commands:\n{cmd_text}")
    
    def action_back(self):
        """Go back to previous screen."""
        self.app.pop_screen()
    
    def action_refresh(self):
        """Refresh all data."""
        self.notify("Refreshing...")
        threading.Thread(target=self._load_gpu_data, daemon=True).start()
