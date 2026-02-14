from textual.app import ComposeResult
from textual.widgets import Label, Button, Header, Footer, Select, Static, Log, Input
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen, ModalScreen
from lib.storage import get_partitions
import os
import subprocess

class FilesystemToolsScreen(Vertical):
    """
    Interface for e2fsprogs (e2fsck, resize2fs, tune2fs).
    """
    
    def __init__(self, target=None):
        super().__init__()
        self.target = target

    CSS = """
    FilesystemToolsScreen {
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
    
    #log-view {
        height: 1fr;
        border: solid $primary-background;
        background: $background;
        overflow-y: scroll;
    }
    
    .action-row {
        height: 3;
        margin-top: 1;
    }
    
    Button {
        margin-right: 1;
    }
    
    #input-resize {
        width: 20;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("💾 FILESYSTEM TOOLS (e2fsprogs)", classes="header-title")
        
        # Partition Selection
        with Vertical(classes="panel-box"):
            yield Label("1. Select Target Partition (ext2/3/4)", classes="panel-title")
            yield Select([], id="sel-part", prompt="Select Partition")
            yield Label("Ensure partition is UNMOUNTED before operations.", classes="text-warning")

        # Operations
        with Vertical(classes="panel-box"):
            yield Label("2. Repair & Check", classes="panel-title")
            with Horizontal(classes="action-row"):
                yield Button("Check & Repair (Safe)", id="btn-check-safe", variant="success", disabled=True)
                yield Button("Force Check (-f)", id="btn-check-force", variant="warning", disabled=True)
        
        with Vertical(classes="panel-box"):
            yield Label("3. Resize Operations", classes="panel-title")
            with Horizontal(classes="action-row"):
                yield Button("Resize to Max", id="btn-resize-max", variant="primary", disabled=True)
                # yield Input(placeholder="e.g. 50G", id="input-resize")
                # yield Button("Resize to Custom", id="btn-resize-custom", disabled=True)

        with Vertical(classes="panel-box"):
            yield Label("4. Tuning", classes="panel-title")
            with Horizontal(classes="action-row"):
                 yield Button("Disable Time Check", id="btn-tune-time", disabled=True)
                 yield Button("Add Journal (ext2->3)", id="btn-tune-journal", disabled=True)

        yield Label("Operation Log:", classes="label")
        yield Log(id="log-view", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_partitions()
        if self.target:
            self.query_one("#sel-part").value = self.target

    def refresh_partitions(self):
        parts = get_partitions()
        opts = []
        for p in parts:
            fs = p.get('fs', '').lower()
            # Loose filter for ext family or unknown (might be corrupted ext)
            if 'ext' in fs or 'unknown' in fs:
                label = f"{p['name']} ({p['size']}) - {p.get('fs', 'unknown')}"
                opts.append((label, p['path']))
        
        # Mock Option
        if os.environ.get("BASELINE_MOCK"):
             opts.append(("Mock Ext4 Partition", "/dev/mock_ext4"))

        self.query_one("#sel-part", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.value != Select.BLANK:
            self.query_one("#btn-check-safe").disabled = False
            self.query_one("#btn-check-force").disabled = False
            self.query_one("#btn-resize-max").disabled = False
            self.query_one("#btn-tune-time").disabled = False
            self.query_one("#btn-tune-journal").disabled = False

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        part = self.query_one("#sel-part", Select).value
        
        if btn == "btn-back":
            self.app.action_nav_imaging()
            return
            
        if not part: return
        
        if btn == "btn-check-safe":
            self.run_cmd(["e2fsck", "-p", part], "Safe Repair")
        elif btn == "btn-check-force":
            self.run_cmd(["e2fsck", "-f", "-y", part], "Force Check")
        elif btn == "btn-resize-max":
            self.run_cmd(["resize2fs", part], "Resize to Max")
        elif btn == "btn-tune-time":
            self.run_cmd(["tune2fs", "-i", "0", part], "Disable Time Check")
        elif btn == "btn-tune-journal":
            self.run_cmd(["tune2fs", "-j", part], "Add Journal")

    def run_cmd(self, cmd, desc):
        self.append_log(f"--- Running: {desc} ---")
        self.append_log(f"Command: {' '.join(cmd)}")
        
        if os.environ.get("BASELINE_MOCK"):
             self.append_log("Mock: Command executed successfully (Simulated).")
             self.notify(f"{desc} Completed (Mock)", severity="success")
             return

        try:
             # Run and capture output
             process = subprocess.Popen(
                 cmd, 
                 stdout=subprocess.PIPE, 
                 stderr=subprocess.STDOUT, 
                 text=True
             )
             
             while True:
                 line = process.stdout.readline()
                 if not line and process.poll() is not None:
                     break
                 if line:
                     self.append_log(line.strip())
                     
             if process.returncode == 0:
                 self.notify(f"{desc} Successful", severity="success")
             else:
                 self.notify(f"{desc} Failed (Exit Code {process.returncode})", severity="error")
                 
        except Exception as e:
             self.append_log(f"Execution Error: {e}")
             self.notify("Error executing command", severity="error")
