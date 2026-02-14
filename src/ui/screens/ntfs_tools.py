from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Static, Log, Input
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen
from lib.storage import get_partitions
import os
import subprocess

class NtfsToolsScreen(Vertical):
    """
    Interface for ntfs-3g utilities (ntfsfix, ntfsinfo, ntfsresize).
    """
    
    def __init__(self, target=None):
        super().__init__()
        self.target = target

    CSS = """
    NtfsToolsScreen {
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
    """

    def compose(self) -> ComposeResult:
        yield Label("🛠️ NTFS TOOLS (ntfs-3g)", classes="header-title")
        
        # Partition Selection
        with Vertical(classes="panel-box"):
            yield Label("1. Select NTFS Partition", classes="panel-title")
            yield Select([], id="sel-part", prompt="Select Partition")
            yield Label("Operations on mounted partitions may fail or be restricted.", classes="text-warning")

        # Operations
        with Vertical(classes="panel-box"):
            yield Label("2. Fix & Repair", classes="panel-title")
            with Horizontal(classes="action-row"):
                yield Button("Quick Fix (ntfsfix)", id="btn-fix", variant="success", disabled=True)
                yield Button("Clear Dirty Flag", id="btn-fix-dirty", variant="warning", disabled=True)
        
        with Vertical(classes="panel-box"):
            yield Label("3. Information & Resize", classes="panel-title")
            with Horizontal(classes="action-row"):
                yield Button("Volume Info", id="btn-info", variant="primary", disabled=True)
                yield Button("Check Resize", id="btn-resize-check", disabled=True)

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
            if 'ntfs' in fs or 'windows' in p.get('name', '').lower():
                label = f"{p['name']} ({p['size']}) - {p.get('fs', 'unknown')}"
                opts.append((label, p['path']))
        
        # Mock Partition
        if os.environ.get("BASELINE_MOCK"):
             opts.append(("Mock Windows Partition", "/dev/mock_ntfs"))

        self.query_one("#sel-part", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.value != Select.BLANK:
            self.query_one("#btn-fix").disabled = False
            self.query_one("#btn-fix-dirty").disabled = False
            self.query_one("#btn-info").disabled = False
            self.query_one("#btn-resize-check").disabled = False

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        part = self.query_one("#sel-part", Select).value
        
        if btn == "btn-back":
            self.app.action_nav_imaging()
            return
            
        if not part: return
        
        if btn == "btn-fix":
            self.run_cmd(["ntfsfix", part], "Quick Repair")
        elif btn == "btn-fix-dirty":
            self.run_cmd(["ntfsfix", "-d", part], "Clear Dirty Flag")
        elif btn == "btn-info":
            self.run_cmd(["ntfsinfo", "-m", part], "Volume Metadata")
        elif btn == "btn-resize-check":
            self.run_cmd(["ntfsresize", "-i", part], "Check Resize Capability")

    def run_cmd(self, cmd, desc):
        self.append_log(f"--- Running: {desc} ---")
        self.append_log(f"Command: {' '.join(cmd)}")
        
        if os.environ.get("BASELINE_MOCK"):
             self.append_log("Mock: Output for simulation...")
             if "ntfsfix" in cmd:
                 self.append_log("Mounting volume... OK")
                 self.append_log("Processing of $MFT and $MFTMirr completed successfully.")
                 self.append_log("NTFS partition /dev/mock_ntfs was processed successfully.")
             elif "ntfsinfo" in cmd:
                 self.append_log("Volume Information:")
                 self.append_log("  Volume Size: 100 GB")
                 self.append_log("  Cluster Size: 4096")
             self.notify(f"{desc} Completed (Mock)", severity="success")
             return

        try:
             res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
             self.append_log(res.stdout)
             if res.returncode == 0:
                 self.notify(f"{desc} Successful", severity="success")
             else:
                 self.notify(f"{desc} Failed (Code {res.returncode})", severity="error")
                 
        except Exception as e:
             self.append_log(f"Execution Error: {e}")
             self.notify("Error executing command", severity="error")
