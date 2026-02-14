from textual.app import ComposeResult
from textual.widgets import Label, Button, Static, Log, DataTable
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from lib.zfs import get_zpool_status, get_zpool_list, import_pools, scrub_pool
import os

class ZfsToolsScreen(Screen):
    """
    Interface for ZFS management (zpool status, list, import).
    """
    BINDINGS = [
        ("escape", "back", "Back"),
        ("r", "refresh", "Refresh Status"),
    ]

    CSS = """
    ZfsToolsScreen {
        background: $background;
    }
    
    .panel-box {
        padding: 1;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface;
        height: auto;
    }
    
    .panel-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    #zpool-list {
        height: auto;
        max-height: 8;
        border: solid $primary-background;
        background: $background;
    }
    
    #zpool-status {
        height: 1fr;
        min-height: 10;
        border: solid $primary-background;
        background: $background;
        padding: 0 1;
        overflow-y: scroll;
    }
    
    .action-row {
        height: 3;
        margin-top: 1;
    }
    
    Button {
        margin-right: 1;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🔱 ZFS MANAGEMENT (OpenZFS)", classes="header-title")
        
        with ScrollableContainer():
            # ZFS Pool List
            with Vertical(classes="panel-box"):
                yield Label("Active Pools (zpool list)", classes="panel-title")
                yield Static(id="zpool-list")

            # Operations
            with Vertical(classes="panel-box"):
                yield Label("Operations", classes="panel-title")
                with Horizontal(classes="action-row"):
                    yield Button("Import All (-a)", id="btn-import", variant="success")
                    yield Button("Refresh Status", id="btn-refresh", variant="primary")
            
            # Detailed Status
            with Vertical(classes="panel-box"):
                yield Label("Pool Details (zpool status)", classes="panel-title")
                yield Static(id="zpool-status")

        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_all()

    def refresh_all(self):
        self.refresh_list()
        self.refresh_status()

    def refresh_list(self):
        self.query_one("#zpool-list", Static).update(get_zpool_list())

    def refresh_status(self):
        self.query_one("#zpool-status", Static).update(get_zpool_status())

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.app.action_nav_imaging()
        elif btn == "btn-refresh":
            self.refresh_all()
            self.notify("ZFS status refreshed.")
        elif btn == "btn-import":
            self.run_import()

    def run_import(self):
        success, msg = import_pools()
        if success:
            self.notify("ZFS Pools imported successfully", severity="success")
            self.refresh_all()
        else:
            self.notify(f"Import failed: {msg}", severity="warning")
