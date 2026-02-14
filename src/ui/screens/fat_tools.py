from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Static, Log
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen
from lib.storage import get_partitions
import os
import subprocess

class FatToolsScreen(Vertical):
    """
    Interface for FAT/exFAT utilities (fsck.fat, fatlabel, exfatlabel).
    """

    CSS = """
    FatToolsScreen {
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
        yield Label("🛠️ FAT/exFAT TOOLS", classes="header-title")
        
        # Partition Selection
        with Vertical(classes="panel-box"):
            yield Label("1. Select FAT/exFAT Partition", classes="panel-title")
            yield Select([], id="sel-part", prompt="Select Partition")
            yield Label("Recommended: Unmount partition before repair.", classes="text-warning")

        # Operations
        with Vertical(classes="panel-box"):
            yield Label("2. Repair & Check", classes="panel-title")
            with Horizontal(classes="action-row"):
                yield Button("Check (fsck.fat/exfat)", id="btn-check", variant="success", disabled=True)
                yield Button("Repair (Interactive)", id="btn-repair", variant="warning", disabled=True)
        
        with Vertical(classes="panel-box"):
            yield Label("3. Label Management", classes="panel-title")
            with Horizontal(classes="action-row"):
                yield Button("View Label", id="btn-label-view", variant="primary", disabled=True)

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
            if any(x in fs for x in ['fat', 'vfat', 'msdos', 'exfat', 'unknown']):
                label = f"{p['name']} ({p['size']}) - {p.get('fs', 'unknown')}"
                opts.append((label, p['path']))
        
        # Mock Partition
        if os.environ.get("BASELINE_MOCK"):
             opts.append(("Mock EFI (FAT32)", "/dev/mock_vfat"))
             opts.append(("Mock USB (exFAT)", "/dev/mock_exfat"))

        self.query_one("#sel-part", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.value != Select.BLANK:
            self.query_one("#btn-check").disabled = False
            self.query_one("#btn-repair").disabled = False
            self.query_one("#btn-label-view").disabled = False

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def get_fs_type(self, part):
        if "mock_vfat" in part: return "vfat"
        if "mock_exfat" in part: return "exfat"
        
        parts = get_partitions()
        return next((p.get('fs', 'vfat').lower() for p in parts if p['path'] == part), "vfat")

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        part = self.query_one("#sel-part", Select).value
        
        if btn == "btn-back":
            self.app.action_nav_imaging()
            return
            
        if not part: return
        
        fs = self.get_fs_type(part)
        
        if btn == "btn-check":
            cmd = ["fsck.vfat", "-n", part] if "fat" in fs else ["fsck.exfat", part]
            self.run_cmd(cmd, f"Check {fs}")
        elif btn == "btn-repair":
            cmd = ["fsck.vfat", "-a", part] if "fat" in fs else ["fsck.exfat", "-p", part]
            self.run_cmd(cmd, f"Repair {fs}")
        elif btn == "btn-label-view":
            cmd = ["fatlabel", part] if "fat" in fs else ["exfatlabel", part]
            self.run_cmd(cmd, f"View Label")

    def run_cmd(self, cmd, desc):
        self.append_log(f"--- Running: {desc} ---")
        self.append_log(f"Command: {' '.join(cmd)}")
        
        if os.environ.get("BASELINE_MOCK"):
             self.append_log(f"Mock: Executing {desc} simulation...")
             if "fsck" in cmd[0]:
                 self.append_log("0x41: No errors found. Dirty bit: 0")
             elif "label" in cmd[0]:
                 self.append_log("LABEL: RECOVERY")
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
