from textual.screen import ModalScreen
from textual.app import ComposeResult
from textual.widgets import Button, Label, Static
from textual.containers import Vertical, Horizontal
import os

class SafeModeModal(ModalScreen):
    CSS = """
    SafeModeModal {
        align: center middle;
        background: $error 20%;
    }
    #dialog {
        padding: 1 2;
        border: thick $error;
        background: $surface;
        width: 60;
        height: auto;
    }
    #title {
        width: 100%;
        text-align: center;
        text-style: bold;
        color: $error;
        margin-bottom: 1;
        background: $error 10%;
        padding: 1;
    }
    .reason-box {
        border: solid $warning;
        padding: 1;
        margin-bottom: 1;
        background: $warning 10%;
    }
    .reason-text {
        color: $warning;
        text-style: bold;
    }
    .info-text {
        margin-bottom: 1;
    }
    .tip-text {
        text-style: italic;
        color: $text-muted;
        margin-bottom: 1;
        margin-left: 2;
    }
    #btn-ack {
        width: 100%;
        margin-top: 1;
    }
    """

    def compose(self) -> ComposeResult:
        reason = os.environ.get("BASELINE_SAFE_REASON", "Graphics Hardware Failure")
        
        with Vertical(id="dialog"):
            yield Label("⚠️  SYSTEM RUNNING IN SAFE MODE  ⚠️", id="title")
            
            yield Label("Why am I seeing this?", classes="info-text")
            with Vertical(classes="reason-box"):
                yield Label(f"Reason: {reason}", classes="reason-text")
            
            yield Label("Limitations:", classes="info-text")
            yield Label("• Interface Layout is restricted (Low Resolution)", classes="tip-text")
            yield Label("• Mouse/Touch input may be unavailable", classes="tip-text")
            yield Label("• Advanced diagnostics require full graphics mode", classes="tip-text")
            
            yield Label("Recommended Actions:", classes="info-text")
            yield Label("1. Reboot and select 'Force 1024x768 Mode'", classes="tip-text")
            yield Label("2. If using VirtualBox/VMware, enable 3D Acceleration", classes="tip-text")
            yield Label("3. Try a different USB port (USB 3.0 preferred)", classes="tip-text")

            yield Button("I Understand - Continue Anyway", variant="error", id="btn-ack")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-ack":
            self.dismiss()
