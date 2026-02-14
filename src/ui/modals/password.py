from textual.screen import ModalScreen
from textual.widgets import Label, Button, Input
from textual.containers import Vertical, Horizontal, Grid

class PasswordModal(ModalScreen):
    """Modal to request password securely."""

    CSS = """
    PasswordModal {
        align: center middle;
        background: $background 80%;
    }
    
    #pwd-dialog {
        width: 60;
        height: auto;
        background: $surface;
        border: solid $accent;
        padding: 1 2;
    }
    
    #pwd-title {
        text-style: bold;
        padding-bottom: 1;
        color: $accent;
    }
    
    #pwd-input {
        margin: 1 0;
    }
    
    #pwd-buttons {
        align: right middle;
        height: 3;
    }
    
    #pwd-buttons Button {
        margin-left: 1;
    }
    """

    def compose(self):
        with Vertical(id="pwd-dialog"):
            yield Label("🔑 Authentication Required", id="pwd-title")
            yield Label("Please enter your sudo password to proceed:", classes="text-muted")
            yield Input(placeholder="Password", password=True, id="pwd-input")
            with Horizontal(id="pwd-buttons"):
                yield Button("Cancel", id="btn-cancel", variant="default")
                yield Button("Unlock", id="btn-ok", variant="primary")

    def on_mount(self):
        self.query_one("#pwd-input").focus()

    def on_button_pressed(self, event):
        if event.button.id == "btn-cancel":
            self.dismiss(None)
        elif event.button.id == "btn-ok":
            self._submit()

    def on_input_submitted(self, event):
        self._submit()

    def _submit(self):
        pwd = self.query_one("#pwd-input").value
        self.dismiss(pwd)
