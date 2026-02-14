from textual.screen import ModalScreen
from textual.app import ComposeResult
from textual.widgets import Button, Label
from textual.containers import Vertical, Horizontal

class ShutdownModal(ModalScreen):
    CSS = """
    ShutdownModal {
        align: center middle;
        background: $background 80%;
    }
    #dialog {
        padding: 1 2;
        border: thick $primary;
        background: $surface;
        width: 60;
        height: auto;
    }
    #title {
        width: 100%;
        text-align: center;
        text-style: bold;
        margin-bottom: 1;
        color: $accent;
    }
    Horizontal {
        align: center middle;
        height: auto;
        margin-bottom: 1;
    }
    Button {
        margin: 0 1;
        min-width: 12;
    }
    #btn-cancel {
        width: 100%;
        margin-top: 1;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical(id="dialog"):
            yield Label("SYSTEM POWER OPTIONS", id="title")
            with Horizontal():
                yield Button("Shutdown", variant="error", id="btn-shutdown")
                yield Button("Reboot", variant="warning", id="btn-reboot")
            with Horizontal():
                yield Button("Restart UI", variant="primary", id="btn-restart")
                yield Button("Cancel", id="btn-cancel")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-shutdown":
            self.app.exit("shutdown")
        elif event.button.id == "btn-reboot":
            self.app.exit("reboot")
        elif event.button.id == "btn-restart":
            self.app.exit("restart_ui")
        elif event.button.id == "btn-cancel":
            self.dismiss()
