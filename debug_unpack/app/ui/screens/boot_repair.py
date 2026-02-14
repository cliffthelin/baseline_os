"""
Enhanced Boot Repair Wizard - Multi-OS boot repair with diagnostics.
"""
from textual.app import ComposeResult
from textual.widgets import Label, Button, DataTable, Log, Static, ProgressBar
from textual.containers import Container, Vertical, Horizontal, VerticalScroll
from textual.screen import Screen
from textual.binding import Binding
from ui.icons import Icons
import threading
import os

from lib.boot_repair import BootRepair


class BootRepairScreen(Screen):
    """
    Comprehensive Boot Repair Wizard with OS discovery and multi-OS support.
    """
    BINDINGS = [
        Binding("escape", "cancel", "Cancel"),
        Binding("r", "refresh", "Refresh"),
    ]

    CSS = """
    BootRepairScreen {
        background: $background;
    }
    
    #main-container {
        padding: 1;
    }
    
    .header-title {
        text-align: center;
        background: $surface;
        color: $accent;
        text-style: bold;
        padding: 1;
        border-bottom: solid $primary;
    }
    
    .section-title {
        color: $primary;
        text-style: bold;
        margin-top: 1;
        padding-left: 1;
    }
    
    #os-table {
        height: 12;
        border: solid $secondary;
        margin: 1;
    }
    
    #issues-panel {
        height: auto;
        min-height: 5;
        max-height: 10;
        background: $surface;
        padding: 1;
        margin: 1;
        border: solid $warning;
    }
    
    .issue-ok {
        color: $success;
    }
    
    .issue-warning {
        color: $warning;
    }
    
    .issue-error {
        color: $error;
    }
    
    #repair-actions {
        height: auto;
        background: $surface;
        padding: 1;
        margin: 1;
        border: solid $primary;
    }
    
    .repair-btn {
        margin-right: 1;
    }
    
    #log-panel {
        height: 1fr;
        min-height: 8;
        border: solid $primary-background;
        margin: 1;
    }
    
    .action-bar {
        height: 3;
        padding: 0 1;
    }
    
    .scanning-label {
        color: $secondary;
        text-style: italic;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🛠️ BOOT REPAIR WIZARD", classes="header-title")
        
        with VerticalScroll(id="main-container"):
            # OS Discovery Section
            yield Label("📋 Discovered Operating Systems", classes="section-title")
            yield DataTable(id="os-table", cursor_type="row")
            
            # Issues Panel
            yield Label("🔍 Detected Issues", classes="section-title")
            yield Static("Select an OS to view issues...", id="issues-panel")
            
            # Repair Actions
            yield Label("🔧 Repair Actions", classes="section-title")
            with Vertical(id="repair-actions"):
                yield Static("Select an OS from the table above", id="repair-info")
                with Horizontal():
                    yield Button("🐧 Repair GRUB", id="btn-repair-grub", variant="success", disabled=True, classes="repair-btn")
                    yield Button("🔄 Rebuild initramfs", id="btn-rebuild-init", variant="warning", disabled=True, classes="repair-btn")
                    yield Button("📝 Fix fstab", id="btn-fix-fstab", disabled=True, classes="repair-btn")
                with Horizontal():
                    yield Button("🪟 Repair Windows Boot", id="btn-repair-windows", variant="primary", disabled=True, classes="repair-btn")
                    yield Button("💿 Repair EFI Entry", id="btn-repair-efi", disabled=True, classes="repair-btn")
                    yield Button("🔄 Rescan", id="btn-rescan", variant="default", classes="repair-btn")
            
            # Log Output
            yield Label("📜 Repair Log", classes="section-title")
            yield Log(id="log-panel", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Close", id="btn-cancel", variant="error")

    def on_mount(self):
        self.repair = BootRepair()
        self.discovered_os = []
        self.selected_os = None
        
        # Setup table columns
        table = self.query_one("#os-table", DataTable)
        table.add_columns("", "OS Name", "Device", "Size", "Format", "EFI", "Status")
        
        # Start scanning
        self.scan_for_os()

    def scan_for_os(self):
        """Scan for installed operating systems."""
        self.query_one("#issues-panel", Static).update("🔄 Scanning for operating systems...")
        
        def do_scan():
            try:
                if os.environ.get("BASELINE_MOCK"):
                    discovered = self.repair.get_mock_discovered_os()
                else:
                    discovered = self.repair.discover_all_os()
                
                self.call_from_thread(self._populate_table, discovered)
            except Exception as e:
                self.call_from_thread(self._show_error, str(e))
        
        threading.Thread(target=do_scan, daemon=True).start()

    def _populate_table(self, discovered: list):
        """Populate the OS table with discovered systems."""
        self.discovered_os = discovered
        table = self.query_one("#os-table", DataTable)
        table.clear()
        
        if not discovered:
            self.query_one("#issues-panel", Static).update(
                "⚠️ No operating systems found.\n\n"
                "This could mean:\n"
                "• No drives are connected\n"
                "• Drives are encrypted (not yet unlocked)\n"
                "• Filesystem is corrupted\n\n"
                "Try connecting a drive and clicking 'Rescan'"
            )
            return
        
        for os_info in discovered:
            icon = os_info.get('icon', '💿')
            name = os_info.get('name', 'Unknown')
            device = os_info.get('device', '')
            size = os_info.get('size', '')
            fmt = os_info.get('format', '')
            
            # Get EFI info
            efi = os_info.get('paired_partitions', {}).get('efi')
            efi_str = efi.get('device', '').split('/')[-1] if efi else "None"
            
            # Get status
            issues = os_info.get('issues', [])
            from ui.icons import Icons
            if any(i.get('severity') == 'error' for i in issues):
                status = f"{Icons.FAILURE} Issues"
            elif any(i.get('severity') == 'warning' for i in issues):
                status = f"{Icons.WARNING} Warning"
            else:
                status = f"{Icons.SUCCESS} OK"
            
            table.add_row(icon, name, device, size, fmt, efi_str, status)
        
        self.query_one("#issues-panel", Static).update("Select an OS from the table to view details")

    def _show_error(self, message: str):
        """Show an error message."""
        from ui.icons import Icons
        self.query_one("#issues-panel", Static).update(f"{Icons.FAILURE} Error: {message}")

    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        """Handle OS selection from table."""
        row_idx = event.cursor_row
        if row_idx < len(self.discovered_os):
            self.selected_os = self.discovered_os[row_idx]
            self._update_details()

    def _update_details(self):
        """Update the issues panel and enable appropriate repair buttons."""
        if not self.selected_os:
            return
        
        os_type = self.selected_os.get('type', '')
        os_name = self.selected_os.get('name', 'Unknown')
        issues = self.selected_os.get('issues', [])
        paired = self.selected_os.get('paired_partitions', {})
        
        # Build issues display
        from ui.icons import Icons
        lines = [f"{Icons.REPORT} {os_name}"]
        lines.append(f"   Device: {self.selected_os.get('device', '')}")
        lines.append(f"   Format: {self.selected_os.get('format', '')} | Size: {self.selected_os.get('size', '')}")
        
        if paired.get('efi'):
            lines.append(f"   EFI: {paired['efi']['device']} ({paired['efi']['size']})")
        if paired.get('boot'):
            lines.append(f"   Boot: {paired['boot']['device']} ({paired['boot']['size']})")
        
        lines.append("")
        lines.append("Issues:")
        
        for issue in issues:
            severity = issue.get('severity', 'info')
            msg = issue.get('message', '')
            if severity == 'error':
                lines.append(f"   {Icons.FAILURE} {msg}")
            elif severity == 'warning':
                lines.append(f"   {Icons.WARNING} {msg}")
            else:
                lines.append(f"   {Icons.SUCCESS} {msg}")
        
        self.query_one("#issues-panel", Static).update("\n".join(lines))
        
        # Update repair info
        self.query_one("#repair-info", Static).update(f"Selected: {os_name} ({os_type.upper()})")
        
        # Enable/disable buttons based on OS type
        is_linux = os_type == 'linux'
        is_windows = os_type == 'windows'
        
        self.query_one("#btn-repair-grub", Button).disabled = not is_linux
        self.query_one("#btn-rebuild-init", Button).disabled = not is_linux
        self.query_one("#btn-fix-fstab", Button).disabled = not is_linux
        self.query_one("#btn-repair-windows", Button).disabled = not is_windows
        self.query_one("#btn-repair-efi", Button).disabled = False  # Always available

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        
        if btn == "btn-cancel":
            self.app.pop_screen()
        elif btn == "btn-rescan":
            self.scan_for_os()
        elif btn == "btn-repair-grub":
            self._run_grub_repair()
        elif btn == "btn-rebuild-init":
            self._run_initramfs_rebuild()
        elif btn == "btn-fix-fstab":
            self._run_fstab_fix()
        elif btn == "btn-repair-windows":
            self._run_windows_repair()
        elif btn == "btn-repair-efi":
            self._run_efi_repair()

    def _append_log(self, message: str):
        """Append message to log panel."""
        self.query_one("#log-panel", Log).write_line(message)

    def _run_grub_repair(self):
        """Run GRUB repair for selected Linux OS."""
        if not self.selected_os:
            return
        
        device = self.selected_os.get('device', '')
        efi = self.selected_os.get('paired_partitions', {}).get('efi')
        efi_device = efi.get('device') if efi else None
        
        self._append_log("=" * 50)
        self._append_log(f"Starting GRUB repair for {device}...")
        self._disable_all_buttons()
        
        def do_repair():
            try:
                success, log = self.repair.repair_grub(device, efi_device)
                for line in log.split('\n'):
                    self.call_from_thread(self._append_log, line)
                if success:
                    self.call_from_thread(self.notify, "GRUB repair successful!", severity="success")
                else:
                    self.call_from_thread(self.notify, "GRUB repair failed", severity="error")
            except Exception as e:
                self.call_from_thread(self._append_log, f"Error: {e}")
            finally:
                self.call_from_thread(self._enable_buttons)
        
        threading.Thread(target=do_repair, daemon=True).start()

    def _run_initramfs_rebuild(self):
        """Rebuild initramfs for selected Linux OS."""
        if not self.selected_os:
            return
        
        device = self.selected_os.get('device', '')
        self._append_log("=" * 50)
        self._append_log(f"Rebuilding initramfs for {device}...")
        self._disable_all_buttons()
        
        def do_rebuild():
            try:
                success, log = self.repair.rebuild_initramfs(device)
                for line in log.split('\n'):
                    self.call_from_thread(self._append_log, line)
                if success:
                    self.call_from_thread(self.notify, "initramfs rebuilt!", severity="success")
                else:
                    self.call_from_thread(self.notify, "Rebuild failed", severity="error")
            except Exception as e:
                self.call_from_thread(self._append_log, f"Error: {e}")
            finally:
                self.call_from_thread(self._enable_buttons)
        
        threading.Thread(target=do_rebuild, daemon=True).start()

    def _run_fstab_fix(self):
        """Fix fstab for selected Linux OS."""
        if not self.selected_os:
            return
        
        device = self.selected_os.get('device', '')
        self._append_log("=" * 50)
        self._append_log(f"Checking fstab for {device}...")
        
        def do_fix():
            try:
                success, log = self.repair.fix_fstab(device)
                for line in log.split('\n'):
                    self.call_from_thread(self._append_log, line)
            except Exception as e:
                self.call_from_thread(self._append_log, f"Error: {e}")
        
        threading.Thread(target=do_fix, daemon=True).start()

    def _run_windows_repair(self):
        """Repair Windows boot."""
        if not self.selected_os:
            return
        
        device = self.selected_os.get('device', '')
        efi = self.selected_os.get('paired_partitions', {}).get('efi')
        efi_device = efi.get('device') if efi else None
        
        self._append_log("=" * 50)
        self._append_log(f"Starting Windows boot repair for {device}...")
        self._disable_all_buttons()
        
        def do_repair():
            try:
                success, log = self.repair.repair_windows_bcd(device, efi_device)
                for line in log.split('\n'):
                    self.call_from_thread(self._append_log, line)
                if success:
                    self.call_from_thread(self.notify, "Windows boot repair successful!", severity="success")
                else:
                    self.call_from_thread(self.notify, "Windows repair completed with warnings", severity="warning")
            except Exception as e:
                self.call_from_thread(self._append_log, f"Error: {e}")
            finally:
                self.call_from_thread(self._enable_buttons)
        
        threading.Thread(target=do_repair, daemon=True).start()

    def _run_efi_repair(self):
        """Repair EFI boot entry."""
        if not self.selected_os:
            return
        
        efi = self.selected_os.get('paired_partitions', {}).get('efi')
        if not efi:
            self._append_log("❌ No EFI partition found for this OS")
            self.notify("No EFI partition found", severity="error")
            return
        
        os_name = self.selected_os.get('name', 'Unknown')
        os_type = self.selected_os.get('type', 'linux')
        efi_device = efi.get('device', '')
        
        # Determine loader path
        if os_type == 'windows':
            loader = "\\EFI\\Microsoft\\Boot\\bootmgfw.efi"
        else:
            loader = "\\EFI\\GRUB\\grubx64.efi"
        
        self._append_log("=" * 50)
        self._append_log(f"Creating EFI boot entry for {os_name}...")
        
        def do_repair():
            try:
                success, log = self.repair.repair_efi_entry(efi_device, os_name, loader)
                for line in log.split('\n'):
                    self.call_from_thread(self._append_log, line)
                if success:
                    self.call_from_thread(self.notify, "EFI entry created!", severity="success")
                else:
                    self.call_from_thread(self.notify, "Failed to create EFI entry", severity="error")
            except Exception as e:
                self.call_from_thread(self._append_log, f"Error: {e}")
        
        threading.Thread(target=do_repair, daemon=True).start()

    def _disable_all_buttons(self):
        """Disable all repair buttons during operation."""
        for btn_id in ["btn-repair-grub", "btn-rebuild-init", "btn-fix-fstab", 
                       "btn-repair-windows", "btn-repair-efi", "btn-rescan"]:
            try:
                self.query_one(f"#{btn_id}", Button).disabled = True
            except:
                pass

    def _enable_buttons(self):
        """Re-enable buttons after operation."""
        self.query_one("#btn-rescan", Button).disabled = False
        if self.selected_os:
            self._update_details()

    def action_cancel(self):
        self.app.pop_screen()

    def action_refresh(self):
        self.scan_for_os()
