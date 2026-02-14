from textual.app import ComposeResult
from textual.widgets import Static, Label, Button, DataTable, ContentSwitcher, ListView, ListItem
from textual.containers import Container, Vertical, Horizontal, Grid, VerticalScroll
from textual.screen import Screen
from textual.binding import Binding
from ui.icons import Icons
import subprocess
import os
import time
from lib.boot_tracker import BootTracker
from lib.boot_loader import BootLoader
from lib.boot_control import BootController
from ui.screens.chroot_repair import ChrootRepairScreen
from ui.screens.win_pass_reset import WinPassResetScreen
from ui.screens.fs_tools import FilesystemToolsScreen
from ui.screens.efi_manager import EfiManagerScreen
from ui.screens.win_surgery import WinSurgeryScreen

class BootSelectionModal(Screen):
    """Modal to select the next boot entry with Safe Mode support"""
    BINDINGS = [("escape", "cancel", "Cancel")]

    CSS = """
    BootSelectionModal {
        align: center middle;
        background: $background 80%;
    }
    #boot-dialog {
        width: 60;
        height: auto;
        border: solid $primary;
        background: $surface;
        padding: 1;
    }
    #boot-list {
        height: 15;
        border: solid #888888;
        margin: 1 0;
    }
    .safe-mode-warning {
        color: $error;
        text-style: bold;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical(id="boot-dialog"):
            yield Label("Select OS for Next Boot", classes="section-title")
            yield ListView(id="boot-list")
            yield Button("Cancel", variant="error", id="btn-cancel")

    def on_mount(self):
        try:
            loader = BootLoader()
            entries = loader.list_entries()
            list_view = self.query_one("#boot-list")
            
            ctrl = BootController()
            
            for entry in entries:
                label = entry['title']
                eid = entry.get('id', entry['index']) 
                
                # Check Safe Mode
                suffix = ""
                warning = False
                if ctrl.check_safe_mode(eid):
                    from ui.icons import Icons
                    suffix = f" {Icons.WARNING} SAFE MODE"
                    warning = True
                
                lbl = Label(f"{label}{suffix}")
                if warning:
                    lbl.add_class("safe-mode-warning")
                    
                item = ListItem(lbl, id=f"boot-{entry['index']}")
                list_view.append(item)
        except Exception as e:
            import traceback
            self.notify(f"Error loading boot entries: {e}")

    def on_list_view_selected(self, event: ListView.Selected):
        entry_id = event.item.id.replace("boot-", "")
        self.dismiss(entry_id)

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-cancel":
            self.dismiss(None)

class BootManagementScreen(VerticalScroll):
    """
    Central Hub for all Boot-related operations.
    Replaces scattered tools in the System Tools menu.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
        ("r", "refresh", "Refresh"),
    ]

    CSS = """
    BootManagementScreen {
        height: 100%;
    }

    .boot-header {
        text-align: center;
        background: $surface;
        color: $accent;
        text-style: bold;
        padding: 1;
        border-bottom: solid $primary;
    }
    
    .status-box {
        background: $surface;
        padding: 1;
        margin: 1;
        border: solid $primary-background;
    }
    
    .status-label {
        color: $secondary;
        text-style: bold;
    }
    
    .tool-grid {
        grid-size: 2;
        grid-gutter: 1;
        padding: 1;
        height: auto;
    }
    
    .section-title {
        padding-left: 1;
        color: $primary;
        text-style: bold;
        margin-top: 1;
    }
    
    .action-btn {
        width: 100%;
        height: 3;
    }
    
    .quick-actions-row {
        height: 3;
        padding: 0 1;
    }
    
    .quick-action-btn {
        margin-right: 1;
        height: 3;
    }
    
    .bottom-bar {
        margin-top: 2;
        border-top: solid $primary-background;
        padding-top: 1;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("👢 BOOT MANAGEMENT CONSOLE", classes="boot-header")
        
        # Status Section
        with Vertical(classes="status-box"):
            yield Label("Current Boot Environment:", classes="status-label")
            yield Label("Loading...", id="lbl-kernel")
            yield Label("Loading...", id="lbl-cmdline")
            yield Label("", id="lbl-last-boot")

        # Quick Actions
        yield Label("🚀 Quick Actions", classes="section-title")
        with Horizontal(classes="quick-actions-row"):
            yield Button("✨ Auto-Repair Boot", id="btn-repair", variant="success", classes="quick-action-btn")
            yield Button("🥾 Select Boot OS", id="btn-boot-select", variant="warning", classes="quick-action-btn")
            yield Button("📜 View Boot Logs", id="btn-logs", variant="primary")

        # Advanced Tools
        yield Label("🛠️ Advanced Configuration", classes="section-title")
        with Grid(classes="tool-grid"):
            yield Button("🎮 Hardware Compatibility", id="btn-hw-compat", classes="action-btn", variant="warning")
            yield Button("Scientific GRUB Tuner", id="btn-tuner", classes="action-btn")
            yield Button("EFI Boot Manager", id="btn-efi", classes="action-btn")
            yield Button("GRUB Config History", id="btn-history", classes="action-btn")
            yield Button("Reinstall GRUB (Raw)", id="btn-install", classes="action-btn")
            
        # Expert / Rescue Tools
        yield Label("🚑 Extreme Rescue & Commands", classes="section-title")
        with Grid(classes="tool-grid"):
             yield Button("Chroot Repair Console", id="btn-chroot", classes="action-btn", variant="error")
             yield Button("Win Pass Reset (chntpw)", id="btn-winpass", classes="action-btn", variant="warning")
             yield Button("Filesystem Repair (e2fsck)", id="btn-fs", classes="action-btn")
             yield Button("Windows Adv Surgery", id="btn-winsurgery", classes="action-btn", variant="error")
             yield Button("Run os-prober", id="btn-prober", classes="action-btn")
             yield Button("Force update-grub", id="btn-update", classes="action-btn")
             yield Button("Verify Config Syntax", id="btn-syntax", classes="action-btn")
            
        with Horizontal(classes="action-bar bottom-bar"):
             yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_info()

    def refresh_info(self):
        # Get Kernel
        try:
            k = subprocess.check_output(["uname", "-sr"], text=True).strip()
            self.query_one("#lbl-kernel").update(f"Kernel: {k}")
        except:
             self.query_one("#lbl-kernel").update("Kernel: Unknown")

        # Get Cmdline
        try:
            with open("/proc/cmdline", "r") as f:
                cmd = f.read().strip()
                # Truncate if too long
                if len(cmd) > 80: cmd = cmd[:77] + "..."
                self.query_one("#lbl-cmdline").update(f"Cmdline: {cmd}")
        except:
            self.query_one("#lbl-cmdline").update("Cmdline: Unknown")
            
        # Get Last Boot Status
        ctrl = BootController()
        hist = ctrl.get_history()
        attempts = hist.get("attempts", [])
        if attempts:
             last = attempts[0]
             self.query_one("#lbl-last-boot").update(f"Last Handoff Attempt: {last['target_name']} ({last['timestamp']})")
        else:
             self.query_one("#lbl-last-boot").update("Last Handoff Attempt: None")

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.app.switch_dashboard()
        elif btn == "btn-repair":
            self.run_boot_repair()
        elif btn == "btn-logs":
            self.run_boot_logs()
        elif btn == "btn-boot-select":
            self.run_boot_select()
        elif btn == "btn-tuner":
            self.run_tuner()
        elif btn == "btn-efi":
            self.run_efi()
        elif btn == "btn-history":
            self.run_history()
        elif btn == "btn-install":
            self.run_install()
        elif btn == "btn-chroot":
            self.run_chroot()
        elif btn == "btn-winpass":
            self.run_winpass()
        elif btn == "btn-fs":
            self.run_fs()
        elif btn == "btn-winsurgery":
            self.run_winsurgery()
        elif btn == "btn-prober":
             self.app.run_safe(
                 ["os-prober"], 
                 SafetyLevel.SAFE, 
                 "OS Prober", 
                 "Scans all disks for other operating systems to add to the boot menu."
             )
        elif btn == "btn-update":
             self.app.run_safe(
                 ["update-grub"], 
                 SafetyLevel.CAUTION, 
                 "Update GRUB", 
                 "Regenerates the main GRUB configuration file based on detected OS targets.",
                 risks=["May overwrite manual changes in /boot/grub/grub.cfg", "Potential boot failure if misconfigured"],
                 undo="A backup of the old config is kept in the Vault."
             )
        elif btn == "btn-syntax":
             self.app.run_native_tool(["grub-script-check", "/boot/grub/grub.cfg"], "Config Syntax Check")
        elif btn == "btn-hw-compat":
             self.run_hw_compat()

    def run_hw_compat(self):
        """Open Hardware Compatibility screen."""
        from ui.screens.hw_compat_screen import HwCompatScreen
        self.app.push_screen(HwCompatScreen())

    def run_chroot(self):
        self.app.push_screen(ChrootRepairScreen())

    def run_winpass(self):
        self.app.push_screen(WinPassResetScreen())

    def run_fs(self):
        self.app.push_screen(FilesystemToolsScreen())

    def run_winsurgery(self):
        self.app.push_screen(WinSurgeryScreen())

    def run_boot_repair(self):
        # Log attempt
        tracker = BootTracker()
        tracker.log_attempt("System", "Auto-Repair Wizard", "Initiated via GUI")
        
        from ui.screens.boot_repair import BootRepairScreen
        self.app.install_screen(BootRepairScreen(), name="boot_repair")
        self.app.push_screen("boot_repair")

    def run_boot_logs(self):
        self.app.run_native_tool(["journalctl", "-b", "--no-pager"], "Current Boot Logs")
        
    def run_tuner(self):
        # Log attempt
        tracker = BootTracker()
        tracker.log_attempt("System", "GRUB Tuner", "Opened Tuner UI")
        
        from ui.screens.grub_tuner import GrubTunerScreen
        self.app.install_screen(GrubTunerScreen(), name="grub_tuner")
        self.app.push_screen("grub_tuner")

    def run_efi(self):
        self.app.push_screen(EfiManagerScreen())
        
    def run_history(self):
        from ui.screens.grub_history import GrubHistoryScreen
        self.app.install_screen(GrubHistoryScreen(), name="grub_hist")
        self.app.push_screen("grub_hist")
        
    def run_install(self):
        from ui.screens.installer_ui import InstallerScreen
        self.app.push_screen(InstallerScreen())
        
    def run_boot_select(self):
        def handle_select(entry_index):
            if entry_index is not None:
                # Need to map index to real Boot ID (0001, etc.)
                # BootLoader list_entries returns dict with index, id, title
                # BootSelectionModal uses index as list ID.
                # We need to fetch ID again or pass it.
                # Re-fetching for safety.
                loader = BootLoader()
                entries = loader.list_entries()
                target_entry = next((e for e in entries if str(e['index']) == str(entry_index)), None)
                
                if target_entry:
                     eid = target_entry.get('id', f"{entry_index:04x}") # Fallback
                     title = target_entry.get('title', 'Unknown')
                     
                     ctrl = BootController()
                     self.notify(f"Preparing handoff to {title}...", severity="information")
                     
                     # Force screen update
                     self.refresh(layout=True)
                     
                     # Handoff
                     if ctrl.handoff(eid, title, metadata=target_entry):
                         # If handoff returns (e.g. mock mode or kexec fail), notify.
                         # If it reboots, we won't see this.
                         self.notify("Reboot initiated...", severity="warning")
                     else:
                         self.notify("Handoff failed.", severity="error")
                else:
                    self.notify("Invalid selection.", severity="error")
        
        try:
             self.app.push_screen(BootSelectionModal(), handle_select)
        except Exception as e:
             self.notify(f"Failed to open boot selection: {e}", severity="error")
