from textual.app import ComposeResult
from textual.screen import ModalScreen
from textual.widgets import Label, Button, Input
from textual.containers import Vertical, Horizontal
import os
import shutil
from pathlib import Path
from lib.persistence import set_vault_config, set_public_vault_config, POINTER_FILE, PUBLIC_POINTER_FILE, APP_NAME

class PersistenceSetupScreen(ModalScreen):
    """Modal screen for Initial Persistence Configuration"""
    
    CSS = """
    PersistenceSetupScreen {
        align: center middle;
        background: $background 80%;
    }
    
    #setup-container {
        width: 60;
        height: auto;
        border: thick $primary;
        background: $surface;
        padding: 2;
    }
    
    .title {
        text-align: center;
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }
    
    .instruction {
        text-align: center;
        margin-bottom: 2;
        color: $foreground;
    }
    
    Input {
        margin-bottom: 2;
    }
    
    #controls {
        align: center middle;
    }
    
    Button {
        margin: 0 1;
    }
    """
    
    def __init__(self, mode: str = "private"):
        super().__init__()
        self.mode = mode
        if self.mode == "private":
            self.default_path = os.path.expanduser("~/.baseline_os_vault")
            self.title = "Personal Persistence Vault"
            self.instruction = "Stores your custom Themes, Secrets, Keys, and Private Logs.\nThis is YOUR personal workspace."
        else:
            self.default_path = os.path.expanduser("~/baseline_docs")
            self.title = "Documentation & Help Vault"
            self.instruction = "Stores global Manuals, Walkthroughs, and Community Guides.\nThis is a PUBLIC resource."

    def compose(self) -> ComposeResult:
        with Vertical(id="setup-container"):
            yield Label(self.title, classes="title")
            yield Label(self.instruction, classes="instruction")
            
            yield Input(self.default_path, id="input-path")
            
            with Horizontal(id="controls"):
                yield Button("Initialize Vault", variant="primary", id="btn-save")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-save":
            path_str = self.query_one("#input-path").value
            self.action_save(path_str)
    
    def on_input_submitted(self, event: Input.Submitted) -> None:
        self.action_save(event.value)

    def action_save(self, path_str: str) -> None:
        if not path_str.strip():
            self.notify("Path cannot be empty!", severity="error")
            return
            
        try:
            # Expand ~
            full_path = os.path.expanduser(path_str)
            path = Path(full_path)
            
            # Create if not exists
            if not path.exists():
                path.mkdir(parents=True, exist_ok=True)
            
            # Check write permissions
            test_file = path / ".write_test"
            test_file.touch()
            test_file.unlink()
            
            # Save configuration (pointer file)
            if self.mode == "private":
                set_vault_config(full_path)
                self.notify("Personal Vault Initialized", severity="success")
            else:
                set_public_vault_config(full_path)
                self.notify("Public Documentation Redirected", severity="success")
            
            self.dismiss(True)
            
        except Exception as e:
            self.notify(f"Error creating vault: {e}", severity="error")
