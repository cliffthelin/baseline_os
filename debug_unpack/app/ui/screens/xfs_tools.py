from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Static, Log
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen
from lib.storage import get_partitions
import os
import subprocess

class XfsToolsScreen(Vertical):
    """
    Interface for xfsprogs utilities (xfs_repair, xfs_info, xfs_growfs).
    """

    CSS = """
    XfsToolsScreen {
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
        yield Label("🛠️ XFS TOOLS (xfsprogs)", classes="header-title")
        
        # Partition Selection
        with Vertical(classes="panel-box"):
            yield Label("1. Select XFS Partition", classes="panel-title")
            yield Select([], id="sel-part", prompt="Select Partition")
            yield Label("Ensure partition is UNMOUNTED for repair (or ro-mounted).", classes="text-warning")

        # Operations
        with Vertical(classes="panel-box"):
            yield Label("2. Repair & Check", classes="panel-title")
            with Horizontal(classes="action-row"):
                yield Button("Check Only (-n)", id="btn-check", variant="success", disabled=True)
                yield Button("Repair (Basic)", id="btn-repair", variant="warning", disabled=True)
                yield Button("Force Log Zero (-L)", id="btn-repair-force", variant="error", disabled=True)
        
        with Vertical(classes="panel-box"):
            yield Label("3. Information & Growth", classes="panel-title")
            with Horizontal(classes="action-row"):
                yield Button("Volume Info (xfs_info)", id="btn-info", variant="primary", disabled=True)
                yield Button("Grow Filesystem", id="btn-grow", disabled=True)

        yield Label("Operation Log:", classes="label")
        yield Log(id="log-view", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_partitions()

    def refresh_partitions(self):
        parts = get_partitions()
        opts = []
        for p in parts:
            fs = p.get('fs', '').lower()
            if 'xfs' in fs or 'unknown' in fs:
                label = f"{p['name']} ({p['size']}) - {p.get('fs', 'unknown')}"
                opts.append((label, p['path']))
        
        # Mock Partition
        if os.environ.get("BASELINE_MOCK"):
             opts.append(("Mock XFS Partition", "/dev/mock_xfs"))

        self.query_one("#sel-part", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.value != Select.BLANK:
            self.query_one("#btn-check").disabled = False
            self.query_one("#btn-repair").disabled = False
            self.query_one("#btn-repair-force").disabled = False
            self.query_one("#btn-info").disabled = False
            self.query_one("#btn-grow").disabled = False

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        part = self.query_one("#sel-part", Select).value
        
        if btn == "btn-back":
            self.app.action_nav_imaging()
            return
            
        if not part: return
        
        if btn == "btn-check":
            self.run_cmd(["xfs_repair", "-n", part], "Check Only")
        elif btn == "btn-repair":
            self.run_cmd(["xfs_repair", part], "Basic Repair")
        elif btn == "btn-repair-force":
            self.run_cmd(["xfs_repair", "-L", part], "Force Log Zeroing (Dangerous)")
        elif btn == "btn-info":
            # xfs_info usually works on mount point
            parts = get_partitions()
            mnt = next((p['mountpoint'] for p in parts if p['path'] == part and p.get('mountpoint')), None)
            if not mnt and not os.environ.get("BASELINE_MOCK"):
                self.notify("Partition must be MOUNTED for xfs_info", severity="error")
                return
            self.run_cmd(["xfs_info", mnt or part], "Volume Information")
        elif btn == "btn-grow":
            parts = get_partitions()
            mnt = next((p['mountpoint'] for p in parts if p['path'] == part and p.get('mountpoint')), None)
            if not mnt and not os.environ.get("BASELINE_MOCK"):
                self.notify("Partition must be MOUNTED to grow XFS", severity="error")
                return
            self.run_cmd(["xfs_growfs", mnt or part], "Grow Filesystem")

    def run_cmd(self, cmd, desc):
        self.append_log(f"--- Running: {desc} ---")
        self.append_log(f"Command: {' '.join(cmd)}")
        
        if os.environ.get("BASELINE_MOCK"):
             self.append_log("Mock: Output for simulation...")
             if "xfs_repair" in cmd:
                 self.append_log("Phase 1 - find and verify superblock...")
                 self.append_log("Phase 2 - using internal log")
                 self.append_log("Phase 3 - scan and clear agi unlinked lists...")
                 self.append_log("done")
             elif "xfs_info" in cmd:
                 self.append_log("meta-data=/dev/mock_xfs       isize=512    agcount=4, agsize=6553600 blks")
                 self.append_log("         =                       sectsz=512   attr=2, projid32bit=1")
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
