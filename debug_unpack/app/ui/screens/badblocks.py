from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Static, Log, ProgressBar
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from lib.storage import get_disks
from lib.forensics import run_badblocks
import os
import threading
import time

class SurfaceScannerScreen(Vertical):
    """
    Visual interface for badblocks surface scanning.
    """

    CSS = """
    SurfaceScannerScreen {
        background: $background;
    }
    
    .panel-box {
        padding: 1;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface;
    }
    
    .panel-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    #scan-progress {
        width: 100%;
        margin: 1 0;
    }
    
    .stats-row {
        height: auto;
        margin-top: 1;
        padding: 1;
        background: $surface-lighten-1;
        border: solid $primary-background;
    }
    
    .stat-item {
        margin-right: 4;
    }
    
    .error-count {
        color: $error;
        text-style: bold;
    }
    
    #log-view {
        height: 1fr;
        border: solid $primary-background;
        background: $background;
    }
    
    #btn-stop {
        display: none;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🧱 PHYSICAL SURFACE SCANNER (badblocks)", classes="header-title")
        
        with ScrollableContainer():
            # Selection
            with Vertical(classes="panel-box"):
                yield Label("1. Select Target Disk", classes="panel-title")
                yield Select([], id="sel-disk", prompt="Select Disk")
                
                yield Label("2. Select Scan Mode", classes="panel-title")
                yield Select([
                    ("Read-only (Safe)", "ro"),
                    ("Non-destructive Write (Intense)", "nw")
                ], id="sel-mode", value="ro")

                with Horizontal(classes="action-row"):
                    yield Button("START SCAN", id="btn-start", variant="success", disabled=True)
                    yield Button("STOP SCAN", id="btn-stop", variant="error")

            # Progress & Stats
            with Vertical(classes="panel-box"):
                yield Label("Scan Progress", classes="panel-title")
                yield ProgressBar(total=100, id="scan-progress", show_percentage=True)
                
                with Horizontal(classes="stats-row"):
                    yield Label("Read Errors: 0", id="lbl-read-err", classes="stat-item error-count")
                    yield Label("Write Errors: 0", id="lbl-write-err", classes="stat-item error-count")
                    yield Label("Corruption: 0", id="lbl-corrupt", classes="stat-item error-count")

            yield Label("Bad Block Log:", classes="label")
            yield Log(id="log-view", highlight=True)

        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_disks()

    def refresh_disks(self):
        disks = get_disks()
        opts = []
        for d in disks:
            opts.append((f"{d['name']} ({d['size']}) - {d['model']}", f"/dev/{d['name']}"))
        
        if os.environ.get("BASELINE_MOCK"):
             opts.append(("Mock HDD (500GB)", "/dev/mock_sda"))

        self.query_one("#sel-disk", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.value != Select.BLANK:
            self.query_one("#btn-start").disabled = False

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.stop_scan()
            self.app.action_nav_forensics()
        elif btn == "btn-start":
            self.start_scan()
        elif btn == "btn-stop":
            self.stop_scan()

    def start_scan(self):
        disk = self.query_one("#sel-disk", Select).value
        mode = self.query_one("#sel-mode", Select).value
        if not disk: return
        
        self.is_scanning = True
        self.query_one("#btn-start").disabled = True
        self.query_one("#btn-start").styles.display = "none"
        self.query_one("#btn-stop").styles.display = "block"
        self.query_one("#log-view").clear()
        self.query_one("#log-view").write_line(f"Starting {mode} scan on {disk}...")
        
        self.scan_thread = threading.Thread(target=self.scan_worker, args=(disk, mode), daemon=True)
        self.scan_thread.start()

    def scan_worker(self, disk, mode):
        for update in run_badblocks(disk, mode):
            if not self.is_scanning:
                break
                
            if "error" in update:
                self.app.call_from_thread(self.notify, f"Scan Error: {update['error']}", severity="error")
                break
            
            # Update UI from thread
            self.app.call_from_thread(self.update_ui, update)
            
        self.is_scanning = False
        self.app.call_from_thread(self.on_scan_finished)

    def update_ui(self, data):
        self.query_one("#scan-progress", ProgressBar).progress = data.get("progress", 0)
        self.query_one("#lbl-read-err").update(f"Read Errors: {data.get('read_errors', 0)}")
        self.query_one("#lbl-write-err").update(f"Write Errors: {data.get('write_errors', 0)}")
        self.query_one("#lbl-corrupt").update(f"Corruption: {data.get('corruption', 0)}")
        
        if data.get('read_errors', 0) > 0 or data.get('write_errors', 0) > 0:
             self.query_one("#log-view").write_line(f"BLOCK ERROR DETECTED at offset {data.get('current_block', 'unknown')}")

    def on_scan_finished(self):
        self.query_one("#btn-start").disabled = False
        self.query_one("#btn-start").styles.display = "block"
        self.query_one("#btn-stop").styles.display = "none"
        self.query_one("#log-view").write_line("Scan sequence completed.")
        self.notify("Surface scan finished.")

    def stop_scan(self):
        self.is_scanning = False
