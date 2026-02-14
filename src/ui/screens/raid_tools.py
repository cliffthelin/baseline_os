from textual.app import ComposeResult
from textual.widgets import Label, Button, Static, Log, DataTable
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from lib.raid import get_raid_status, assemble_arrays, get_array_details, stop_array
import os

class RaidToolsScreen(Vertical):
    """
    Interface for Software RAID management (mdstat, details, assemble).
    """

    CSS = """
    RaidToolsScreen {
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
    
    #mdstat-view {
        height: auto;
        min-height: 5;
        max-height: 10;
        border: solid $primary-background;
        background: $background;
        padding: 0 1;
    }
    
    #array-details {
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
        yield Label("⚔️ RAID MANAGEMENT (mdadm)", classes="header-title")
        
        with ScrollableContainer():
            # RAID Status (/proc/mdstat)
            with Vertical(classes="panel-box"):
                yield Label("Current RAID Status (/proc/mdstat)", classes="panel-title")
                yield Static(id="mdstat-view")

            # Operations & Active Arrays
            with Vertical(classes="panel-box"):
                yield Label("Operations", classes="panel-title")
                with Horizontal(classes="action-row"):
                    yield Button("Assemble All (--assemble --scan)", id="btn-assemble", variant="success")
                    yield Button("Refresh", id="btn-refresh", variant="primary")
            
            # Array Details
            with Vertical(classes="panel-box"):
                yield Label("Array Details / Logs", classes="panel-title")
                yield Log(id="array-details", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_all()

    def refresh_all(self):
        self.refresh_mdstat()
        self.append_log("Scan completed. Refreshing UI...")

    def refresh_mdstat(self):
        status = get_raid_status()
        self.query_one("#mdstat-view").update(status)

    def append_log(self, message):
        self.query_one("#array-details").write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.app.action_nav_imaging()
        elif btn == "btn-refresh":
            self.refresh_all()
            self.notify("Status refreshed.")
        elif btn == "btn-assemble":
            self.run_assemble()

    def run_assemble(self):
        self.append_log("--- Assembling RAID Arrays ---")
        success, msg = assemble_arrays()
        self.append_log(msg)
        if success:
            self.notify("RAID Assembled successfully", severity="success")
            self.refresh_all()
        else:
            self.notify("Assembly failed or no arrays found", severity="warning")
