from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Input
from textual.containers import Container, Vertical, Horizontal
from textual.screen import ModalScreen
import subprocess

class FormatDialog(ModalScreen):
    """
    Modal dialog to format a partition.
    """
    CSS = """
    #format-dialog {
        padding: 1 2;
        border: thick $error;
        height: auto;
        width: 60;
        align: center middle;
        background: $surface;
    }
    
    .warning-text {
        color: $error;
        text-style: bold;
        text-align: center;
        margin-bottom: 1;
    }
    """

    def __init__(self, device: str):
        super().__init__()
        self.device = device

    def compose(self) -> ComposeResult:
        with Vertical(id="format-dialog"):
            yield Label(f"⚠️ FORMAT /dev/{self.device}", classes="header-title")
            yield Label("ALL DATA WILL BE LOST!", classes="warning-text")
            
            yield Label("Select Filesystem:")
            yield Select([
                ("EXT4 (Linux)", "ext4"),
                ("FAT32 (Universal)", "vfat"),
                ("NTFS (Windows)", "ntfs"),
                ("EXFAT (Large USB)", "exfat"),
            ], prompt="Select Format...", id="sel-fs")
            
            yield Label("Volume Label (Optional):")
            yield Input(placeholder="New Label", id="inp-label")
            
            with Horizontal(classes="action-bar", style="margin-top: 1;"):
                yield Button("Cancel", id="btn-cancel")
                yield Button("FORMAT DRIVE", id="btn-confirm", variant="error", disabled=True)

    def on_select_changed(self, event: Select.Changed) -> None:
        self.query_one("#btn-confirm", Button).disabled = not event.value

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-cancel":
            self.dismiss(False)
        elif event.button.id == "btn-confirm":
            self.run_format()

    def run_format(self):
        fs = self.query_one("#sel-fs", Select).value
        label = self.query_one("#inp-label", Input).value
        
        cmd = []
        if fs == "ext4":
            cmd = ["mkfs.ext4", "-F"]
            if label: cmd.extend(["-L", label])
        elif fs == "vfat":
            cmd = ["mkfs.vfat", "-I"]
            if label: cmd.extend(["-n", label])
        elif fs == "ntfs":
            cmd = ["mkfs.ntfs", "-f"] # fast format
            if label: cmd.extend(["-L", label])
        elif fs == "exfat":
            cmd = ["mkfs.exfat"]
            if label: cmd.extend(["-n", label])
            
        cmd.append(f"/dev/{self.device}")
        
        self.notify(f"Formatting {self.device} as {fs}...", severity="information")
        
        try:
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode == 0:
                self.notify(f"Successfully formatted {self.device}", severity="success")
                self.dismiss(True)
            else:
                self.notify(f"Format Failed: {res.stderr}", severity="error")
                self.dismiss(False) # Still dismiss or keep open? Dismiss to show toast easier.
        except Exception as e:
            self.notify(f"Error: {e}", severity="error")
            self.dismiss(False)
