from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Static, DataTable, Log, Input
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from textual.binding import Binding
from lib.btrfs import get_btrfs_mounts, list_subvolumes, get_scrub_status, start_scrub, create_snapshot, delete_subvolume
import os

class BtrfsToolsScreen(Screen):
    """
    Subvolume and Snapshot manager for Btrfs filesystems.
    """
    BINDINGS = [
        Binding("escape", "back", "Back"),
        Binding("r", "refresh", "Refresh"),
    ]

    CSS = """
    BtrfsToolsScreen {
        background: $background;
    }
    
    .panel-box {
        padding: 1;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface;
    }
    
    #subvol-table {
        height: 1fr;
        min-height: 10;
        border: solid $primary-background;
        margin: 1 0;
    }
    
    .action-row {
        height: 3;
        margin-top: 1;
    }
    
    Button {
        margin-right: 1;
    }
    
    #scrub-box {
        height: auto;
        border: solid $warning;
        padding: 1;
        margin-top: 1;
    }
    
    .status-text {
        color: $accent;
        text-style: italic;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🌀 BTRFS MANAGEMENT TOOLS", classes="header-title")
        
        with Vertical(classes="panel-box"):
            yield Label("1. Select Btrfs Filesystem", classes="panel-title")
            yield Select([], id="sel-mount", prompt="Select Mount Point")
        
        with Horizontal():
            # Left: Subvolume/Snapshot List
            with Vertical(classes="panel-box", id="subvol-panel"):
                yield Label("2. Subvolumes / Snapshots", classes="panel-title")
                yield DataTable(id="subvol-table", cursor_type="row")
                
                with Horizontal(classes="action-row"):
                    yield Button("Snapshot", id="btn-snapshot", variant="success", disabled=True)
                    yield Button("Delete", id="btn-delete", variant="error", disabled=True)
                    yield Button("Refresh", id="btn-refresh-sub")

            # Right: Maintenance
            with Vertical(classes="panel-box", id="maintenance-panel"):
                yield Label("3. Health & Maintenance", classes="panel-title")
                yield Label("Scrub Status:", classes="label")
                yield Label("Unknown", id="lbl-scrub-status", classes="status-text")
                
                with Vertical(id="scrub-box"):
                    yield Button("Start Online Scrub", id="btn-scrub-start", variant="warning", disabled=True)
                
                yield Label("Snapshot Name:", classes="label", id="lbl-snap-name")
                yield Input(placeholder="snap_name", id="input-snap-name")

        yield Label("Operation Log:", classes="label")
        yield Log(id="log-view", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_mounts()

    def refresh_mounts(self):
        mounts = get_btrfs_mounts()
        opts = [(f"{m['mountpoint']} ({m['device']})", m['mountpoint']) for m in mounts]
        self.query_one("#sel-mount", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.value != Select.BLANK:
            self.current_mount = event.value
            self.refresh_subvolumes()
            self.refresh_maintenance()
            self.query_one("#btn-scrub-start").disabled = False
            self.query_one("#btn-snapshot").disabled = False

    def refresh_subvolumes(self):
        table = self.query_one("#subvol-table", DataTable)
        table.clear(columns=True)
        table.add_columns("ID", "Subvolume/Snapshot Path")
        
        subvols = list_subvolumes(self.current_mount)
        for sv in subvols:
            table.add_row(sv['id'], sv['path'], key=sv['path'])

    def refresh_maintenance(self):
        status = get_scrub_status(self.current_mount)
        self.query_one("#lbl-scrub-status").update(status)

    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        self.selected_subvol = str(event.row_key.value)
        self.query_one("#btn-delete").disabled = False
        self.query_one("#input-snap-name").value = f"{os.path.basename(self.selected_subvol)}_snap"

    def append_log(self, msg):
        self.query_one("#log-view", Log).write_line(msg)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.app.action_nav_imaging()
        elif btn == "btn-refresh-sub":
            if hasattr(self, 'current_mount'): self.refresh_subvolumes()
        elif btn == "btn-scrub-start":
            self.action_scrub()
        elif btn == "btn-snapshot":
            self.action_snapshot()
        elif btn == "btn-delete":
            self.action_delete()

    def action_scrub(self):
        self.append_log(f"Starting scrub on {self.current_mount}...")
        success, out = start_scrub(self.current_mount)
        self.append_log(out)
        self.refresh_maintenance()
        if success: self.notify("Scrub started", severity="info")

    def action_snapshot(self):
        if not hasattr(self, 'selected_subvol'):
            self.notify("Select a subvolume first", severity="warn")
            return
            
        snap_name = self.query_one("#input-snap-name", Input).value
        if not snap_name:
            self.notify("Provide a snapshot name", severity="error")
            return
            
        source = os.path.join(self.current_mount, self.selected_subvol)
        dest = os.path.join(self.current_mount, "snapshots", snap_name)
        
        self.append_log(f"Snapshotting {self.selected_subvol} -> {dest}...")
        
        # Ensure snapshot dir exists
        snap_dir = os.path.join(self.current_mount, "snapshots")
        if os.environ.get("BASELINE_MOCK"):
             pass
        else:
             os.makedirs(snap_dir, exist_ok=True)
             
        success, out = create_snapshot(source, dest)
        self.append_log(out)
        if success:
            self.notify("Snapshot created", severity="success")
            self.refresh_subvolumes()
        else:
            self.notify("Failed to create snapshot", severity="error")

    def action_delete(self):
        if not hasattr(self, 'selected_subvol'): return
        
        path = os.path.join(self.current_mount, self.selected_subvol)
        self.append_log(f"Deleting subvolume {self.selected_subvol}...")
        
        success, out = delete_subvolume(path)
        self.append_log(out)
        if success:
            self.notify("Deleted successfully", severity="success")
            self.refresh_subvolumes()
            self.query_one("#btn-delete").disabled = True
        else:
            self.notify("Delete failed", severity="error")
