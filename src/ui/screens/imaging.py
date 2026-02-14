from textual.app import ComposeResult
from textual.widgets import Static, Label, Button
from textual.containers import Container, Vertical, Horizontal, Grid, VerticalScroll
from textual.screen import Screen
from textual.binding import Binding
import os

from ui.screens.fs_tools import FilesystemToolsScreen
from ui.screens.ntfs_tools import NtfsToolsScreen
from ui.screens.lvm_tools import LvmToolsScreen
from ui.screens.raid_tools import RaidToolsScreen
from ui.screens.xfs_tools import XfsToolsScreen
from ui.screens.zfs_tools import ZfsToolsScreen
from ui.screens.nwipe_tools import NwipeToolsScreen
from ui.screens.fat_tools import FatToolsScreen
from ui.screens.btrfs_tools import BtrfsToolsScreen
from ui.screens.backup_wizard import BackupWizard
from ui.screens.ddrescue_wizard import DdrescueWizard
from ui.screens.clone_wizard import CloneWizard

class ImagingScreen(Static):
    """
    Dedicated screen for Disk Imaging, Cloning, and Backup operations.
    Refactored to Tabbed Interface.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
    ]

    CSS = """
    ImagingScreen {
        background: $background;
        padding: 0 1;
    }
    
    .header-title {
        text-align: center;
        background: $surface;
        color: $accent;
        text-style: bold;
        padding: 1;
        border-bottom: solid $primary;
    }
    
    .intro-label {
        padding: 1;
        text-align: center;
        color: $text-muted;
    }

    .imaging-grid {
        grid-size: 2;
        grid-gutter: 1;
        padding: 1;
        height: auto;
    }

    .action-btn {
        width: 100%; 
        height: 3;
    }
    
    .tool-card {
        background: $surface-lighten-1;
        padding: 1;
        margin: 1;
        border: solid $primary-background;
        height: auto;
    }

    .card-title {
        color: $secondary;
        text-style: bold;
        padding-bottom: 1;
    }

    .card-desc {
        color: $text-muted;
        padding-bottom: 1;
    }

    .card-status {
        color: $text-darken-1;
        font-style: italic;
        padding-top: 0;
        padding-bottom: 1;
        text-align: right;
        font-size: 0.8;
    }

    .action-bar {
        height: auto;
        margin-top: 1;
        border-top: solid $primary-background;
        padding-top: 1;
        align: center middle;
    }
    
    TabbedContent {
        height: 1fr;
    }
    
    #drive-selector {
        margin: 1;
    }
    """

    def compose(self) -> ComposeResult:
        from textual.widgets import TabbedContent, TabPane
        from ui.widgets.drive_selector import DriveSelector
        
        yield Label("💾 DISK & BACKUP CONSOLE", classes="header-title")
        yield DriveSelector(id="drive-selector", prompt="Select Drive/Partition for Operations")
        yield Label("Selected target applies to tools below where supported.", classes="text-muted", id="lbl-helper")
        
        with TabbedContent():
            
            # --- TAB 1: DASHBOARD ---
            with TabPane("Dashboard", id="tab-dash"):
                yield Label("Common Actions", classes="intro-label")
                with Grid(classes="imaging-grid"):
                     
                     # Card 1: Burn Image
                     with Vertical(classes="tool-card"):
                        yield Label("🔥 Burn ISO/Image", classes="card-title")
                        yield Label("Write a bootable ISO or disk image to a USB drive.", classes="card-desc")
                        yield Label("✅ Ready - Full UI", classes="card-status")
                        yield Button("Launch Flasher (dd)", id="btn-flash", variant="primary", classes="action-btn")

                     # Card 2: Build ISO
                     with Vertical(classes="tool-card"):
                        yield Label("📀 Build Baseline OS ISO", classes="card-title")
                        yield Label("Compile all components and create the bootable Baseline OS ISO image.", classes="card-desc")
                        yield Label("✅ Ready - Scripted", classes="card-status")
                        yield Button("Build ISO", id="btn-build-iso", variant="success", classes="action-btn")

            # --- TAB 2: RESCUE ---
            with TabPane("Rescue", id="tab-rescue"):
                yield DdrescueWizard(id="wizard-rescue")

            # --- TAB 3: CLONE ---
            with TabPane("Clone", id="tab-clone"):
                yield CloneWizard(id="wizard-clone")

            # --- TAB 4: BACKUP ---
            with TabPane("Backup", id="tab-backup"):
                yield BackupWizard(id="wizard-backup")
            
            # --- TAB 5: UTILITIES ---
            with TabPane("Utilities", id="tab-utils"):
                yield Label("Filesystem & Management Tools", classes="intro-label")
                with Grid(classes="imaging-grid"):
                    
                    # FS Tools
                    yield Button("🔧 Filesystem Repair (e2fsck)", id="btn-fs-tools", classes="action-btn")
                    yield Button("🛠️ NTFS Tools", id="btn-ntfs-tools", classes="action-btn")
                    yield Button("🛠️ XFS Tools", id="btn-xfs-tools", classes="action-btn")
                    yield Button("💾 FAT/exFAT Tools", id="btn-fat-tools", classes="action-btn")
                    yield Button("🌀 Btrfs Tools", id="btn-btrfs-tools", classes="action-btn")
                    
                    # Volume Management
                    yield Button("📦 LVM Management", id="btn-lvm-tools", classes="action-btn")
                    yield Button("⚔️ RAID Management", id="btn-raid-tools", classes="action-btn")
                    yield Button("🔱 ZFS Management", id="btn-zfs-tools", classes="action-btn")
                    
                    # Wipe
                    yield Button("🛡️ Secure Wipe (nwipe)", id="btn-nwipe-tools", variant="error", classes="action-btn")

        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        # We manually check IDs because some buttons are inside nested widgets (Wizards)
        # But Wizards handle their own buttons mostly, usually with stop()
        # If an event bubbles up here, it means the Wizard didn't stop it (or we allow it)
        
        if btn == "btn-back":
            self.app.action_nav_dashboard()
        elif btn == "btn-flash":
            self.run_flash()
        elif btn == "btn-build-iso":
            self.action_build_iso()
        elif btn == "btn-fs-tools":
            self.run_fs_tools()
        elif btn == "btn-ntfs-tools":
            self.run_ntfs_tools()
        elif btn == "btn-lvm-tools":
            self.run_lvm_tools()
        elif btn == "btn-raid-tools":
            self.run_raid_tools()
        elif btn == "btn-xfs-tools":
            self.run_xfs_tools()
        elif btn == "btn-zfs-tools":
            self.run_zfs_tools()
        elif btn == "btn-nwipe-tools":
            self.run_nwipe_tools()
        elif btn == "btn-fat-tools":
            self.run_fat_tools()
        elif btn == "btn-btrfs-tools":
            self.run_btrfs_tools()

    def run_flash(self):
        from ui.screens.flash_v2 import FlashScreen
        self.app.push_screen(FlashScreen())

    def run_fs_tools(self):
        target = self.query_one("#drive-selector").value
        self.app.switch_content(FilesystemToolsScreen(target=target))

    def run_ntfs_tools(self):
        target = self.query_one("#drive-selector").value
        self.app.switch_content(NtfsToolsScreen(target=target))

    def run_lvm_tools(self):
        self.app.switch_content(LvmToolsScreen())

    def run_raid_tools(self):
        from ui.screens.raid_tools import RaidToolsScreen
        self.app.switch_content(RaidToolsScreen())

    def run_xfs_tools(self):
        from ui.screens.xfs_tools import XfsToolsScreen
        self.app.switch_content(XfsToolsScreen())

    def run_zfs_tools(self):
        from ui.screens.zfs_tools import ZfsToolsScreen
        self.app.switch_content(ZfsToolsScreen())

    def run_nwipe_tools(self):
        from ui.screens.nwipe_tools import NwipeToolsScreen
        self.app.switch_content(NwipeToolsScreen())

    def run_fat_tools(self):
        from ui.screens.fat_tools import FatToolsScreen
        self.app.switch_content(FatToolsScreen())

    def run_btrfs_tools(self):
        from ui.screens.btrfs_tools import BtrfsToolsScreen
        self.app.switch_content(BtrfsToolsScreen())

    def action_build_iso(self):
        script_path = os.path.join(self.app.PROJECT_ROOT, "make_iso.sh")
        self.app.run_native_tool(
            cmd=["sudo", script_path],
            title="Building Baseline OS ISO. This may take a while."
        )
