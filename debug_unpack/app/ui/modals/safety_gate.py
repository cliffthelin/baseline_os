from textual.app import ComposeResult
from textual.widgets import Label, Button, Input, Static
from textual.containers import Vertical, Horizontal
from textual.screen import ModalScreen
from lib.runner import SafetyLevel

class SafetyGateModal(ModalScreen):
    """
    Firmware-grade safety gating modal.
    """
    def __init__(self, tool_name: str, safety_level: SafetyLevel, description: str, risks: list = None, undo: str = None):
        super().__init__()
        self.tool_name = tool_name
        self.safety_level = safety_level
        self.description = description
        self.risks = risks or ["Potential data loss", "System instability"]
        self.undo = undo or "No automatic undo available. Ensure you have a backup."

    CSS = """
    SafetyGateModal {
        align: center middle;
        background: $background 80%;
    }
    
    #gate-dialog {
        width: 70;
        height: auto;
        border: thick $primary;
        background: $surface;
        padding: 1 2;
    }
    
    .gate-header {
        text-align: center;
        text-style: bold;
        margin-bottom: 1;
    }
    
    .level-SAFE { color: $success; }
    .level-CAUTION { color: $warning; }
    .level-DANGER { color: $error; }
    
    .section-title {
        text-style: bold;
        margin-top: 1;
        color: $accent;
    }
    
    .risk-item {
        color: $error;
        margin-left: 2;
    }
    
    #input-confirm {
        margin-top: 1;
    }
    
    Horizontal {
        margin-top: 2;
        align: center middle;
    }
    
    Button {
        margin: 0 1;
    }
    """

    def compose(self) -> ComposeResult:
        level_class = f"level-{self.safety_level.value}"
        
        with Vertical(id="gate-dialog"):
            yield Label(f"⚠️ {self.safety_level.value} OPERATION: {self.tool_name}", classes=f"gate-header {level_class}")
            yield Label(self.description)
            
            yield Label("What could go wrong?", classes="section-title")
            for risk in self.risks:
                yield Label(f"• {risk}", classes="risk-item")
                
            yield Label("Rollback / Escape route", classes="section-title")
            yield Label(self.undo)
            
            if self.safety_level == SafetyLevel.DANGER:
                phrase = f"CONFIRM {self.tool_name.upper()}"
                yield Label(f"\nTYPE PHRASE TO CONFIRM: [bold]{phrase}[/]", classes="risk-item")
                yield Input(placeholder="Type phrase here...", id="input-confirm")
                yield Button("Execute Destructive Action", variant="error", id="btn-proceed", disabled=True)
            else:
                yield Button("Proceed", variant="success", id="btn-proceed")
                
            yield Button("Cancel / Back to Safety", variant="primary", id="btn-cancel")

    def on_input_changed(self, event: Input.Changed):
        if self.safety_level == SafetyLevel.DANGER:
            phrase = f"CONFIRM {self.tool_name.upper()}"
            self.query_one("#btn-proceed").disabled = (event.value != phrase)

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-proceed":
            self.dismiss(True)
        else:
            self.dismiss(False)
