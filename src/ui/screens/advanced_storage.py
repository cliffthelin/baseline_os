from textual.app import ComposeResult
from textual.widgets import Label, Button, TabbedContent, TabPane, RichLog
from textual.containers import Container, Vertical
from textual.screen import Screen
import subprocess

class AdvancedStorageScreen(Screen):
    """
    Advanced Storage Management (RAID, LVM, ZFS).
    """
    BINDINGS = [
        ("escape", "back", "Back"),
        ("r", "refresh", "Refresh Tab"),
        ("1", "tab_raid", "RAID"),
        ("2", "tab_lvm", "LVM"),
        ("3", "tab_zfs", "ZFS"),
    ]

    def compose(self) -> ComposeResult:
        yield Label("🏯 ADVANCED STORAGE", classes="header-title")
        
        with TabbedContent():
            with TabPane("Software RAID (mdadm)"):
                yield RichLog(id="log-raid", highlight=True)
                yield Button("Refresh RAID", id="btn-raid")
            
            with TabPane("LVM Volumes"):
                yield RichLog(id="log-lvm", highlight=True)
                yield Button("Refresh LVM", id="btn-lvm")
            
            with TabPane("ZFS Pools"):
                yield RichLog(id="log-zfs", highlight=True)
                yield Button("Refresh ZFS", id="btn-zfs")
                
        with Container(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_raid()
        self.refresh_lvm()
        self.refresh_zfs()

    def refresh_raid(self):
        log = self.query_one("#log-raid", RichLog)
        log.clear()
        try:
            with open("/proc/mdstat", "r") as f:
                log.write(f.read())
            
            # Detailed scan
            res = subprocess.run(["mdadm", "--detail", "--scan"], capture_output=True, text=True)
            log.write("\n-- Scan Details --\n")
            log.write(res.stdout)
        except:
             log.write("No RAID detected (or /proc/mdstat missing).")

    def refresh_lvm(self):
        log = self.query_one("#log-lvm", RichLog)
        log.clear()
        try:
            res = subprocess.run(["vgs"], capture_output=True, text=True)
            log.write("-- Volume Groups --\n")
            log.write(res.stdout)
            
            res2 = subprocess.run(["lvs"], capture_output=True, text=True)
            log.write("\n-- Logical Volumes --\n")
            log.write(res2.stdout)
        except FileNotFoundError:
             log.write("LVM tools not found.")

    def refresh_zfs(self):
        log = self.query_one("#log-zfs", RichLog)
        log.clear()
        try:
            res = subprocess.run(["zpool", "status"], capture_output=True, text=True)
            log.write(res.stdout)
        except:
             log.write("ZFS tools not found or no pools imported.")

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-back":
            self.action_back()
        elif event.button.id == "btn-raid":
            self.refresh_raid()
        elif event.button.id == "btn-lvm":
            self.refresh_lvm()
        elif event.button.id == "btn-zfs":
            self.refresh_zfs()

    def action_back(self):
        self.app.switch_dashboard()

    def action_refresh(self):
        # Refresh based on active tab
        tabs = self.query_one(TabbedContent)
        if tabs.active == "tab-1": # textual generates tab ids? 
            # TabbedContent doesn't expose clean active ID easily without set IDs
            # Let's just refresh ALL for simplicity and robustness
            self.refresh_raid()
            self.refresh_lvm()
            self.refresh_zfs()
            self.notify("Storage Status Refreshed.")
        else:
            # Fallback refresh all
            self.refresh_raid()
            self.refresh_lvm()
            self.refresh_zfs()

    def action_tab_raid(self):
        self.query_one(TabbedContent).active = "tab-1"

    def action_tab_lvm(self):
        self.query_one(TabbedContent).active = "tab-2"

    def action_tab_zfs(self):
        self.query_one(TabbedContent).active = "tab-3"
