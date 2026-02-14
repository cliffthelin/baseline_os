from textual.app import ComposeResult
from textual.widgets import Static, Label, Button, Collapsible, DataTable
from textual.screen import ModalScreen
from textual.containers import Grid
import time
from textual.containers import Container, Vertical, Horizontal
from ui.icons import Icons
import os
import threading
from lib.gemini_client import GeminiClient
from lib.ai_context import get_system_context
from lib.hardware import get_hardware_info
from lib.boot_intel import detect_installed_os, get_boot_entries
from lib.boot_intel import detect_installed_os, get_boot_entries
from lib.storage import get_disks, mount_all_partitions

class AIInsightPanel(Static):
    """Top panel: AI System Insight"""
    def compose(self) -> ComposeResult:
        is_mock = os.environ.get("BASELINE_MOCK")
        from ui.icons import Icons
        
        yield Label(f"{Icons.AI_BOT} AI SYSTEM INSIGHT", classes="insight-title")
        
        if is_mock:
            yield Label(
                "⚠️  CRITICAL INSIGHT: The primary Windows OS partition (nvme0n1p3) has a "
                "\"dirty bit\" set and showing 3 recent failed boot attempts in the logs related "
                "to 'NTFS.sys'. This is likely the source of your problem. A recent RAM change "
                "(32GB -> 64GB) was also detected, but passed initial memory checks.",
                classes="critical-insight"
            )
        else:
            yield Label("Scanning system state...", id="lbl-ai-status")
        
        # Removed Explain/Suggest buttons as per Zero Waste requirement
        pass

    def on_mount(self):
        # Initial check
        self.update_ai_status()
        # Poll for API key availability (e.g. after vault unlock)
        # We keep a reference to stop it once found
        self._poll_timer = self.set_interval(2.0, self.update_ai_status)

    def update_ai_status(self):
        # Check if Mock Mode
        if os.environ.get("BASELINE_MOCK"):
             return

        client = GeminiClient()
        lbl = self.query_one("#lbl-ai-status")
        
        # Check ScanTracker for critical errors/warnings override
        from lib.scan_tracker import ScanTracker
        tracker = ScanTracker()
        stats = tracker.get_scan_stats()
        
        if stats.get('failed', 0) > 0:
            journal = tracker.get_journal()
            latest = next((x for x in journal if x['severity'] == "ERROR"), None)
            msg = latest['message'] if latest else "Check Problem Journal"
            count = stats['failed']
            suffix = f" (+{count-1} more)" if count > 1 else ""
            lbl.update(f"❌ SYSTEM ERROR: {msg}{suffix}")
            # Use a class that highlights it (critical-insight is yellow, maybe add error class style later or reuse)
            lbl.set_classes("critical-insight") 
            return

        if stats.get('warning', 0) > 0:
            journal = tracker.get_journal()
            latest = next((x for x in journal if x['severity'] == "WARNING"), None)
            msg = latest['message'] if latest else "Check Problem Journal"
            count = stats['warning']
            suffix = f" (+{count-1} more)" if count > 1 else ""
            lbl.update(f"⚠️ SYSTEM WARNING: {msg}{suffix}")
            lbl.set_classes("critical-insight")
            # We allow falling through if you want AI to still scan, but usually warning should be visible
            # Let's return to keep it focused
            return

        if client.api_key:
             # Key detected.
             try:
                 current_text = str(lbl.renderable)
             except AttributeError:
                 # Fallback if renderable is not exposed or changed in Textual version
                 current_text = "Configure API Key" 
             
             # If we see ANY failure message, we MUST check status immediately
             # Check for old and new strings to be safe
             triggers = ["Configure", "Scanning", "Missing", "Locked"]
             if any(t in current_text for t in triggers):
                 if not hasattr(self, "_analysis_started"):
                     lbl.update("✅ Key Detected. Contacting Gemini...")
                     threading.Thread(target=self._fetch_insight, daemon=True).start()
                     self._analysis_started = True
                     
                     if hasattr(self, "_poll_timer"):
                         self._poll_timer.stop()
        else:
             # Key missing
             from lib.scan_tracker import ScanTracker
             from lib.persistence import is_vault_unlocked, is_vault_encrypted
             
             tracker = ScanTracker()
             stats = tracker.get_scan_stats()
             total = stats['passed'] + stats['warning'] + stats['failed']
             
             status_msg = ""
             if is_vault_encrypted():
                 if not is_vault_unlocked():
                     status_msg = "[bold yellow]Vault Locked.[/] Unlock in Settings/Terminal."
                 else:
                     status_msg = "[bold orange]Vault Unlocked - Key Empty.[/] Save API Key in Settings."
             else:
                 status_msg = "[bold yellow]API Key Not Configured.[/] Configure in Settings."

             if total == 0:
                  lbl.update(f"✅ SCAN REQUIRED: Hardware valid.\n{status_msg}")
             else:
                  lbl.update(f"✅ SCAN COMPLETE: {stats['passed']} OK, {stats['failed']} Fail.\n{status_msg}")
             
             lbl.set_classes("status-good")
             if hasattr(self, "_analysis_started"):
                 del self._analysis_started

    def _fetch_insight(self):
        ctx = get_system_context()
        client = GeminiClient()
        prompt = f"Analyze this system context and provide a 1-sentence status summary and 1 critical alert if any issue is found:\n{ctx}"
        
        resp = client.generate_content(prompt)
        self.app.call_from_thread(self._update_insight, resp)

    def _update_insight(self, text):
        from lib.scan_tracker import ScanTracker
        tracker = ScanTracker()
        
        text_lower = text.lower()
        if "critical" in text_lower or "failure" in text_lower or "error" in text_lower:
             tracker.increment_scan("failed")
        elif "warning" in text_lower or "attention" in text_lower:
             tracker.increment_scan("warning")
        else:
             tracker.increment_scan("passed")
             
        self.query_one("#lbl-ai-status").update(f"🤖 GEMINI INSIGHT: {text}")

    def on_button_pressed(self, event: Button.Pressed):
        from lib.gemini_client import GeminiClient
        from lib.diagnose import LocalAdviceEngine
        from lib.scan_tracker import ScanTracker
        
        client = GeminiClient()
        btn_id = event.button.id
        
        if btn_id == "btn-explain" or btn_id == "btn-suggest":
            if client.api_key:
                # Direct to AI Chat for complex analysis
                self.app.action_nav_chat()
                self.notify("Consulting AI for detailed analysis...")
            else:
                # Fallback to local rule engine
                tracker = ScanTracker()
                issues = tracker.get_journal()
                
                if not issues:
                    self.notify("No issues detected to explain.")
                    return
                
                # Pick the most severe issue
                top_issue = issues[0] # Journal is typically already sorted by timestamp/severity
                engine = LocalAdviceEngine()
                # Try to find a rule match by parsing the issue message
                # This is a bit heuristic since issue messages are strings
                advice = {"explanation": "Local analysis inconclusive.", "suggestion": "Consult logs for more info."}
                
                for key in engine.RULES.keys():
                    if key in top_issue['message']:
                        status = "FAIL" if top_issue['type'] == "ERROR" else "WARN"
                        advice = engine.get_advice(key, status, top_issue['message'])
                        break
                
                if btn_id == "btn-explain":
                    self.app.push_screen(
                        # Simple modal placeholder for now
                        # In production we'd use a dedicated AdviceScreen
                        # (Passing title and content for a default prompt)
                        "help"
                    )
                    self.notify(f"EXPLAIN: {advice['explanation']}")
                else:
                    self.notify(f"SUGGESTION: {advice['suggestion']}")


class SystemInfoPanel(Static):
    """Expanded panel: Full System Information"""
    def compose(self) -> ComposeResult:
        from ui.icons import Icons
        from ui.widgets.hardware_tree import HardwareTree
        
        yield Label(f"{Icons.SPY} SYSTEM INFORMATION", classes="insight-title")
        with Horizontal(classes="sub-action-bar"):
             yield Button("Refresh", id="btn-hw-refresh")
             yield Button("Copy Full Report", id="btn-hw-copy")
        
        # New Tree-based view
        yield HardwareTree(id="hw-tree")

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-hw-refresh":
            self.query_one("#hw-tree").refresh_hardware_info()
            self.app.notify("System information refreshed.")
        elif event.button.id == "btn-hw-copy":
            try:
                from lib.persistence import get_log_dir
                import subprocess
                
                report_path = get_log_dir() / "full_system_report.json"
                
                # Capture lshw json
                # This matches the source of truth of the tree
                result = subprocess.run(["lshw", "-json"], capture_output=True, text=True)
                if result.returncode == 0:
                    with open(report_path, "w") as f:
                        f.write(result.stdout)
                    self.app.notify(f"Report saved to {report_path}")
                else:
                    self.app.notify("Failed to generate report (lshw error)", severity="error")
                    
            except Exception as e:
                self.app.notify(f"Failed to save report: {e}", severity="error")

class BootConfirmationScreen(ModalScreen):
    """
    Modal to confirm boot action with countdown.
    """
    CSS = """
    BootConfirmationScreen {
        align: center middle;
        background: $background 80%;
    }
    
    #boot-dialog {
        width: 60;
        height: auto;
        background: $surface;
        border: solid $primary;
        padding: 2;
        layout: vertical;
    }
    
    #boot-title {
        text-align: center;
        text-style: bold;
        padding-bottom: 1;
        background: $primary-background;
        color: $accent;
    }
    
    #boot-message {
        text-align: center;
        margin: 1 0;
    }
    
    #boot-countdown {
        text-align: center;
        text-style: bold;
        color: $warning;
        margin-bottom: 2;
    }
    
    #boot-buttons {
        layout: horizontal;
        align: center middle;
        height: 3;
    }
    
    Button {
        margin: 0 1;
    }
    
    .boot-now {
        background: $success;
        color: black;
    }
    .cancel {
        background: $error;
        color: white;
    }
    """
    
    def __init__(self, entry_name: str, entry_id: str):
        super().__init__()
        self.entry_name = entry_name
        self.entry_id = entry_id
        self.time_left = 10
        self._timer = None
        
    def compose(self) -> ComposeResult:
        yield Container(
            Label(f"BOOT SEQUENCE INITIATED", id="boot-title"),
            Label(f"Preparing to hand off control to:\n[bold]{self.entry_name}[/]", id="boot-message"),
            Label(str(self.time_left), id="boot-countdown"),
            Container(
                Button("BOOT NOW", id="btn-boot", classes="boot-now"),
                Button("CANCEL", id="btn-cancel", classes="cancel"),
                id="boot-buttons"
            ),
            id="boot-dialog"
        )
        
    def on_mount(self):
        self._timer = self.set_interval(1.0, self._tick)
        
    def _tick(self):
        self.time_left -= 1
        self.query_one("#boot-countdown").update(str(self.time_left))
        
        if self.time_left <= 0:
            self._timer.stop()
            self._execute_boot()
            
    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-boot":
            self._timer.stop()
            self._execute_boot()
        elif event.button.id == "btn-cancel":
            self.dismiss()
            
    def _execute_boot(self):
        """Execute the boot handoff with privilege escalation and fallbacks."""
        import subprocess
        import os
        
        # Update the modal UI to show progress
        try:
            self.query_one("#boot-title").update("⏳ EXECUTING BOOT HANDOFF...")
            self.query_one("#boot-message").update(f"Setting next boot: [bold]{self.entry_name}[/]")
            self.query_one("#boot-countdown").update("")
        except:
            pass
        
        is_root = os.geteuid() == 0
        
        def run_cmd(cmd):
            """Run command, escalating to sudo if not root."""
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
                if result.returncode == 0:
                    return True, ""
                # If not root and permission denied, try sudo
                if not is_root and ("permission" in result.stderr.lower() or 
                                     "operation not permitted" in result.stderr.lower() or
                                     result.returncode != 0):
                    result = subprocess.run(["sudo"] + cmd, capture_output=True, text=True, timeout=10)
                    if result.returncode == 0:
                        return True, ""
                    return False, result.stderr.strip()
                return False, result.stderr.strip()
            except Exception as e:
                return False, str(e)
        
        boot_set = False
        error_msg = ""
        
        if self.entry_id.startswith("efi-"):
            clean_id = self.entry_id.replace("efi-", "")
            
            # Strategy 1: efibootmgr -n (UEFI BootNext)
            ok, err = run_cmd(["efibootmgr", "-n", clean_id])
            if ok:
                boot_set = True
            else:
                # Strategy 2: grub-reboot (if GRUB manages boot)
                ok2, err2 = run_cmd(["grub-reboot", clean_id])
                if ok2:
                    boot_set = True
                else:
                    error_msg = f"efibootmgr: {err}\ngrub-reboot: {err2}"
        else:
            # Non-EFI entry (mock or legacy)
            error_msg = "Legacy/mock entries cannot be booted directly."
        
        if not boot_set:
            # Show error ON the modal itself so it's visible
            try:
                self.query_one("#boot-title").update("❌ BOOT HANDOFF FAILED")
                detail = error_msg[:120] if error_msg else "Could not set next boot entry"
                self.query_one("#boot-message").update(f"[bold red]{detail}[/]\n\nPress Cancel to return.")
                self.query_one("#boot-countdown").update("")
            except:
                pass
            self.app.notify(f"Boot failed: {error_msg[:80]}", severity="error")
            return
        
        # Boot entry was set successfully — now reboot
        try:
            self.query_one("#boot-title").update("🔄 REBOOTING...")
            self.query_one("#boot-message").update(f"Handing off to: [bold]{self.entry_name}[/]")
        except:
            pass
        
        # Reboot the system
        ok, err = run_cmd(["systemctl", "reboot"])
        if not ok:
            ok, err = run_cmd(["reboot"])
        if not ok:
            try:
                self.query_one("#boot-title").update("❌ REBOOT FAILED")
                self.query_one("#boot-message").update(f"[bold red]Boot entry set but reboot failed:[/]\n{err[:100]}\n\nReboot manually.")
            except:
                pass
            self.app.notify(f"Reboot failed: {err[:80]}", severity="error")

class BootIntelPanel(Static):
    """Bottom Right: Boot Intelligence with Actionable Menu"""
    def __init__(self, table_id: str = "boot-table", **kwargs):
        super().__init__(**kwargs)
        self.table_id = table_id

    def compose(self) -> ComposeResult:
        from ui.icons import Icons
        yield Label(f"{Icons.BOOT_DISK} BOOT INTELLIGENCE", classes="insight-title")
        yield DataTable(id=self.table_id, cursor_type="row")
        
    def on_mount(self):
        table = self.query_one(f"#{self.table_id}")
        table.add_columns("Menu Item", "Freq", "Last Success", "Last Failure")
        self.refresh_boot()

    def refresh_boot(self):
        table = self.query_one(f"#{self.table_id}")
        table.clear()
        
        # Get Entries
        # For now we use get_boot_entries (EFI) as primary source
        entries = get_boot_entries()
        
        if not entries:
            # Fallback for legacy BIOS or Mock
            table.add_row("Ubuntu 22.04", "12", "Today 08:30", "-", key="mock-1")
            table.add_row("Windows 10", "5", "Yesterday", "2 days ago", key="mock-2")
            return

        for e in entries:
            # Simulate stats since we don't have persistent history yet
            # In a real impl, we'd query a local SQLite db here
            freq = "Unknown"
            last_succ = "-"
            last_fail = "-"
            
            # Simple heuristic: specific OS names might have history
            label = e['label']
            if "Windows" in label:
                last_succ = "Unknown" 
            elif "ubuntu" in label.lower():
                last_succ = "Unknown"
                
            entry_id = f"efi-{e['id']}"
            
            # Add Row
            # active marker
            marker = "✅ " if e.get("active") else ""
            table.add_row(
                f"{marker}{label}", 
                freq, 
                last_succ, 
                last_fail,
                key=entry_id
            )
            
    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        """Handle boot entry click."""
        table = event.data_table
        row_key = event.row_key  # RowKey object (not .value)
        
        # Get label from table
        row = table.get_row(row_key)
        label = str(row[0])  # Convert Text renderable to string
        entry_id = row_key.value  # String like "efi-0001"
        
        # Show confirmation
        self.app.push_screen(BootConfirmationScreen(label, entry_id))

from textual.widgets import TabbedContent, TabPane

class DashboardOverview(Static):
    """Enriched overview pane for the dashboard - Bare Metal Hardware Detection"""
    def compose(self) -> ComposeResult:
        from ui.icons import Icons
        yield Label(f"{Icons.ROCKET} SYSTEM STATUS OVERVIEW", classes="section-sub")
        with Vertical(id="overview-stats"):
            yield Label("⏳ Loading hardware info...", id="lbl-loading")

    def on_mount(self):
        self.run_worker(self._load_hardware_worker, exclusive=True, thread=True)

    def _load_hardware_worker(self):
        # Trigger Auto-mount in background
        threading.Thread(target=self._auto_mount, daemon=True).start()
        self._load_hardware_info()

    def _auto_mount(self):
        """Auto-mount all partitions for tool usage."""
        results = mount_all_partitions()
        # count successes
        mounted = len([r for r in results if "Mounted" in r and "already" not in r])
        if mounted > 0:
             self.app.call_from_thread(self.app.notify, f"Auto-mounted {mounted} partitions.")

    def _load_hardware_info(self):
        """Load hardware info in background thread."""
        import socket
        import os
        from lib.hardware import detect_hardware_changes
        
        info = get_hardware_info()
        
        # Detect hardware changes
        hw_changes = detect_hardware_changes(info)
        
        # Extract ALL info from inxi with proper fallbacks
        data = {
            "hostname": self._get_hostname(info, socket.gethostname()),
            "distro": self._get_distro(info),
            "kernel": self._get_kernel(info),
            "uptime": self._get_uptime_real(),  # Real uptime from /proc
            "machine": self._get_machine(info),
            "cpu": self._get_cpu(info),
            "gpu": self._get_gpu(info),
            "ram": self._get_ram(info),
            "disks": self._get_disk_summary(info),
            "network": self._get_network(info),
            "sensors": self._get_sensors(info),
            "hw_changes": hw_changes,  # Hardware change detection results
        }
        
        self.app.call_from_thread(self._render_overview, data)

    def _render_overview(self, data: dict):
        """Render the hardware overview."""
        container = self.query_one("#overview-stats")
        container.remove_children()
        
        # Hardware Change Alert (if any)
        hw_changes = data.get("hw_changes", {})
        if hw_changes.get("has_changes"):
            severity = hw_changes.get("severity", "info")
            changes = hw_changes.get("changes", [])
            
            if severity == "critical":
                container.mount(Label(f"🔴 [bold red]HARDWARE CHANGE DETECTED[/]"))
            elif severity == "warning":
                container.mount(Label(f"🟡 [bold yellow]Hardware change detected[/]"))
            else:
                container.mount(Label(f"🔵 [bold blue]Hardware change detected[/]"))
            
            # Show top 3 changes
            for change in changes[:3]:
                component = change.get("component", "")
                new_val = change.get("new", "")[:40]
                container.mount(Label(f"   • {component}: {new_val}"))
            
            # Boot recommendations
            recs = hw_changes.get("boot_recommendations", [])
            if recs:
                container.mount(Label("[dim]Recommendations:[/]"))
                for rec in recs[:2]:  # Top 2 recommendations
                    container.mount(Label(f"   {rec}"))
            
            container.mount(Label(""))
        elif hw_changes.get("first_boot"):
            container.mount(Label("🆕 [bold green]First boot - hardware profile saved[/]"))
            container.mount(Label(""))
        
        # System Identity
        container.mount(Label(f"🖥️  Hostname:  [bold blue]{data['hostname']}[/]"))
        container.mount(Label(f"🐧 Distro:    [bold white]{data['distro']}[/]"))
        container.mount(Label(f"🔧 Kernel:    [bold cyan]{data['kernel']}[/]"))
        container.mount(Label(f"⏱️  Uptime:    [bold yellow]{data['uptime']}[/]"))
        container.mount(Label(""))
        
        # Hardware
        container.mount(Label(f"{Icons.TERMINAL} Machine:   [dim]{data['machine']}[/]"))
        container.mount(Label(f"{Icons.CHIP} CPU:       [dim]{data['cpu']}[/]"))
        container.mount(Label(f"{Icons.GPU} GPU:       [dim]{data['gpu']}[/]"))
        container.mount(Label(f"{Icons.RAM} RAM:       [dim]{data['ram']}[/]"))
        container.mount(Label(""))
        
        # Storage & Network
        container.mount(Label(f"{Icons.DISKS} Storage:   [dim]{data['disks']}[/]"))
        container.mount(Label(f"{Icons.NETWORK} Network:   [dim]{data['network']}[/]"))
        
        # Sensors if available
        if data['sensors'] and data['sensors'] != "N/A":
            container.mount(Label(f"{Icons.THERMOMETER}  Sensors:   [dim]{data['sensors']}[/]"))

    def _get_uptime_real(self) -> str:
        """Get real uptime from /proc/uptime - most accurate method."""
        try:
            with open("/proc/uptime", "r") as f:
                uptime_seconds = float(f.read().split()[0])
            
            days = int(uptime_seconds // 86400)
            hours = int((uptime_seconds % 86400) // 3600)
            minutes = int((uptime_seconds % 3600) // 60)
            
            parts = []
            if days > 0:
                parts.append(f"{days}d")
            if hours > 0:
                parts.append(f"{hours}h")
            parts.append(f"{minutes}m")
            
            return " ".join(parts)
        except:
            return "Unknown"

    def _get_hostname(self, info: dict, fallback: str) -> str:
        """Extract hostname from inxi or use fallback."""
        system = info.get("System", {})
        if isinstance(system, list):
            system = system[0] if system else {}
        return system.get("Host", system.get("host", fallback))

    def _get_distro(self, info: dict) -> str:
        """Extract distro info."""
        system = info.get("System", {})
        if isinstance(system, list):
            system = system[0] if system else {}
        distro = system.get("Distro", system.get("distro", "Unknown Linux"))
        # Clean up long distro strings
        if len(str(distro)) > 50:
            distro = str(distro)[:50] + "..."
        return str(distro)

    def _get_kernel(self, info: dict) -> str:
        """Extract kernel version."""
        system = info.get("System", {})
        if isinstance(system, list):
            system = system[0] if system else {}
        kernel = system.get("Kernel", system.get("kernel", ""))
        if not kernel:
            import os
            kernel = os.uname().release
        return str(kernel)

    def _get_machine(self, info: dict) -> str:
        """Extract machine/motherboard info from inxi."""
        machine = info.get("Machine", {})
        if isinstance(machine, list):
            machine = machine[0] if machine else {}
        
        # Try various inxi keys
        vendor = machine.get("System", machine.get("Mobo", machine.get("Type", "")))
        product = machine.get("product", machine.get("Product", ""))
        model = machine.get("model", machine.get("Model", ""))
        
        if product:
            return f"{vendor} {product}".strip()
        elif model:
            return f"{vendor} {model}".strip()
        elif vendor:
            return str(vendor)
        return "Generic PC"

    def _get_cpu(self, info: dict) -> str:
        """Extract CPU info from inxi."""
        cpu = info.get("CPU", {})
        if isinstance(cpu, list):
            cpu = cpu[0] if cpu else {}
        
        # Try various inxi output formats
        model = cpu.get("Info", cpu.get("model", cpu.get("Model", "")))
        
        # If model is a dict (inxi format), extract the actual model name
        if isinstance(model, dict):
            model = model.get("model", str(model))
        
        if not model:
            # Fallback to /proc/cpuinfo
            try:
                with open("/proc/cpuinfo", "r") as f:
                    for line in f:
                        if "model name" in line.lower():
                            model = line.split(":")[1].strip()
                            break
            except:
                model = "Unknown CPU"
        
        # Clean up long CPU strings
        model = str(model)
        if len(model) > 60:
            model = model[:60] + "..."
        return model

    def _get_gpu(self, info: dict) -> str:
        """Extract GPU info from inxi or lspci."""
        graphics = info.get("Graphics", {})
        if isinstance(graphics, list):
            graphics = graphics[0] if graphics else {}
        
        gpus = []
        
        # Try to find all devices (Device-1, Device-2, Device-3...)
        # Inxi uses keys like Device-1, Device-2
        for key, val in graphics.items():
            if key.startswith("Device"):
                # Extract model from dict or string
                if isinstance(val, dict):
                     # Prefer model, driver, or just the string representation
                     # Often 'model' contains the name? Or try getting the value itself if simple.
                     # In inxi json: "Device-1": { "driver": "...", "vendor": "...", "model": "..." }
                     # But sometimes it's "Device-1": "NVIDIA..."
                     name = val.get("model", val.get("driver", str(val)))
                     gpus.append(str(name))
                else:
                     gpus.append(str(val))
        
        if gpus:
            # Deduplicate and join
            unique_gpus = sorted(list(set(gpus)))
            return " + ".join(unique_gpus)
        
        # Fallback to lspci
        try:
            import subprocess
            result = subprocess.run(
                ["lspci", "-nn"],
                capture_output=True,
                text=True,
                timeout=5
            )
            detected_gpus = []
            for line in result.stdout.splitlines():
                if "VGA" in line or "3D" in line:
                    # Extract just the device name
                    # lspci: 01:00.0 VGA compatible controller [0300]: NVIDIA Corporation AD102 [GeForce RTX 4090] [10de:2684] (rev a1)
                    # We want "NVIDIA ... [GeForce RTX 4090]"
                    parts = line.split(":", 2) # Limit split to avoid splitting inside name
                    if len(parts) >= 3:
                        # parts[2] is the description
                        desc = parts[2].strip()
                        # Clean up [10de:...] suffix if present
                        desc = desc.split("[")[0].strip() if "[" in desc and desc.endswith("]") else desc
                        # Better strategy: keep [Model Name] if present
                        # Usually lspci output is: Vendor [ID] Model [ID]
                        # Let's just take the string after the second colon
                        detected_gpus.append(desc[:40]) # limit length
            
            if detected_gpus:
                return " + ".join(sorted(list(set(detected_gpus))))
        except:
            pass
        
        return "N/A"

    def _get_ram(self, info: dict) -> str:
        """Extract RAM info from inxi or /proc/meminfo."""
        memory = info.get("Memory", {})
        if isinstance(memory, list):
            memory = memory[0] if memory else {}
        
        ram = memory.get("RAM", memory.get("ram", ""))
        if ram:
            return str(ram)
        
        # Fallback to /proc/meminfo
        try:
            with open("/proc/meminfo", "r") as f:
                content = f.read()
            
            total = 0
            avail = 0
            for line in content.splitlines():
                if line.startswith("MemTotal:"):
                    total = int(line.split()[1]) // 1024  # KB to MB
                elif line.startswith("MemAvailable:"):
                    avail = int(line.split()[1]) // 1024
            
            used = total - avail
            total_gb = total / 1024
            used_gb = used / 1024
            pct = (used / total * 100) if total > 0 else 0
            
            return f"{used_gb:.1f} / {total_gb:.1f} GiB ({pct:.1f}%)"
        except:
            return "Unknown"

    def _get_disk_summary(self, info: dict) -> str:
        """Get disk summary with health status."""
        drives = info.get("Drives", [])
        if not drives:
            # Fallback to lsblk
            try:
                import subprocess
                result = subprocess.run(
                    ["lsblk", "-d", "-o", "NAME,SIZE,TYPE", "--noheadings"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                disks = []
                for line in result.stdout.splitlines():
                    parts = line.split()
                    if len(parts) >= 2 and parts[2] == "disk":
                        disks.append(f"{parts[0]} ({parts[1]})")
                if disks:
                    return ", ".join(disks[:3])  # First 3 disks
            except:
                pass
            return "No drives detected"
        
        # Summarize from inxi drives
        summaries = []
        for drive in drives[:3]:  # First 3 drives
            if isinstance(drive, dict):
                name = drive.get("name", drive.get("ID", "disk"))
                size = drive.get("size", drive.get("Size", ""))
                health = drive.get("smart", drive.get("SMART", ""))
                
                # Clean name
                if "/" in str(name):
                    name = name.split("/")[-1]
                
                if health and "pass" in str(health).lower():
                    summaries.append(f"{name} ({size}) ✅")
                elif health:
                    summaries.append(f"{name} ({size}) ⚠️")
                else:
                    summaries.append(f"{name} ({size})")
        
        return ", ".join(summaries) if summaries else "No drives detected"

    def _get_network(self, info: dict) -> str:
        """Get network interface summary."""
        network = info.get("Network", {})
        if isinstance(network, list):
            network = network[0] if network else {}
        
        # Try to find active interface
        device = network.get("Device-1", network.get("IF-1", ""))
        if device:
            return str(device)[:50]
        
        # Fallback: check for active interfaces
        try:
            import subprocess
            result = subprocess.run(
                ["ip", "-o", "link", "show", "up"],
                capture_output=True,
                text=True,
                timeout=5
            )
            ifaces = []
            for line in result.stdout.splitlines():
                parts = line.split(":")
                if len(parts) >= 2:
                    iface = parts[1].strip().split("@")[0]
                    if iface not in ["lo"]:
                        ifaces.append(iface)
            if ifaces:
                return ", ".join(ifaces[:3])
        except:
            pass
        
        return "No active interfaces"

    def _get_sensors(self, info: dict) -> str:
        """Get sensor readings."""
        sensors = info.get("Sensors", {})
        if isinstance(sensors, list):
            sensors = sensors[0] if sensors else {}
        
        if not sensors:
            # Try sensors command
            try:
                import subprocess
                result = subprocess.run(
                    ["sensors"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                for line in result.stdout.splitlines():
                    if "Core 0" in line or "CPU" in line:
                        parts = line.split(":")
                        if len(parts) >= 2:
                            temp = parts[1].strip().split()[0]
                            return f"CPU: {temp}"
            except:
                pass
            return "N/A"
        
        parts = []
        if sensors.get("CPU"):
            parts.append(f"CPU: {sensors['CPU']}")
        if sensors.get("GPU"):
            parts.append(f"GPU: {sensors['GPU']}")
        
        return ", ".join(parts) if parts else "N/A"

class Dashboard(Static):
    CSS = """
    .dashboard-primary {
        height: 60%;
        border-bottom: solid $secondary;
        overflow-y: auto;
        background: $surface;
    }
    .dashboard-secondary {
        height: 40%;
        overflow-y: auto;
        background: $surface;
    }
    """
    def compose(self) -> ComposeResult:
        with Vertical():
            with TabbedContent():
                with TabPane("Dashboard"):
                    # Boot Menu FIRST (Priority)
                    with Vertical():
                         # Pass unique table_id to avoid DOM conflict with the other tab
                         yield BootIntelPanel(table_id="boot-table-main", id="boot-panel-main", classes="dashboard-primary")
                         yield DashboardOverview(classes="dashboard-secondary")
                with TabPane("System Information"):
                    yield SystemInfoPanel()
                with TabPane("Boot Intelligence"):
                    # Use default or distinct ID
                    yield BootIntelPanel(table_id="boot-table-tab", id="boot-panel-tab")
