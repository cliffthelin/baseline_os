from textual.app import ComposeResult
from textual.widgets import Label, Button, Input
from textual.containers import Vertical, Horizontal
from textual.screen import ModalScreen

class UnlockDialog(ModalScreen):
    def __init__(self, device_name: str):
        super().__init__()
        self.device_name = device_name

    def compose(self) -> ComposeResult:
        with Vertical(id="unlock-dialog"):
            yield Label(f"🔒 UNLOCK VOLUME: /dev/{self.device_name}", id="unlock-title")
            yield Label("Enter LUKS Passphrase:")
            yield Input(placeholder="Passphrase", password=True, id="inp-passphrase")
            
            with Horizontal(id="unlock-buttons"):
                yield Button("Unlock", id="btn-unlock", variant="success")
                yield Button("Cancel", id="btn-cancel")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-cancel":
            self.dismiss(None)
        elif event.button.id == "btn-unlock":
            passphrase = self.query_one("#inp-passphrase", Input).value
            self.dismiss(passphrase)

    def on_mount(self) -> None:
        self.query_one("#inp-passphrase").focus()
