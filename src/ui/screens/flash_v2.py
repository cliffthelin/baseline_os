import sys
from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, ProgressBar
from ui.widgets.drive_selector import DriveSelector # Import Selector
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen, ModalScreen
import subprocess
import os

from lib.runner import SafetyLevel

# Get project root from environment or assume current directory (3 levels up from screens)
PROJECT_ROOT = os.getenv("PROJECT_ROOT", os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
ISO_FILE_PATH = os.path.join(PROJECT_ROOT, "dist", "baseline_os.iso")

class FlashScreen(Screen):
    BINDINGS = [
        ("escape", "back", "Back"),
        ("b", "burn", "Burn Image"),
    ]

    CSS = """
    #flash-wrapper {
        layout: vertical;
        padding: 2;
        border: thick $accent;
        height: 32;
        width: 80%;
        align: center middle;
        overflow-y: auto;
    }
    
    .status-label {
        text-align: center;
        margin: 1 0;
    }

    .category-label {
        color: $text-muted;
        margin-top: 1;
    }

    .drive-select {
        width: 100%;
        height: auto;
        margin-bottom: 2;
        border: solid $accent;
    }
    
    .action-bar {
        align: center middle;
        height: 3;
        margin-top: 2;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("💾 ISO FLASHER (Burn Image)", classes="header-title")
        
        # Use a Vertical container with fixed height to prevent recursion
        with Vertical(id="flash-wrapper"):
            # Source
            yield Label("Source Image:", classes="category-label")
            yield Label(f"Default ISO: {ISO_FILE_PATH}", id="lbl-source", classes="status-label")
            
            # Target Selector
            yield Label("Target USB Drive:", classes="category-label")
            yield DriveSelector(id="drive-selector", classes="drive-select")
            
            # Action
            with Horizontal(classes="action-bar"):
                yield Button("Back", id="btn-back")
                yield Button("Build ISO", id="btn-build", variant="primary")
                yield Button("FLASH USB 🔥", id="btn-burn", variant="error", disabled=not os.path.exists(ISO_FILE_PATH))

    def on_mount(self):
        # Initial check for ISO file existence
        self.check_ready()

    async def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-back":
            self.action_back()
        elif event.button.id == "btn-burn":
            await self.action_burn()
        elif event.button.id == "btn-build":
            self.action_build()

    def action_back(self):
        self.app.pop_screen() 

    def action_build(self):
        script_path = os.path.join(PROJECT_ROOT, "make_iso.sh")
        self.app.run_native_tool(["sudo", script_path], "Building Baseline OS ISO (This may take time)")
        self.check_ready()

    async def action_burn(self):
        if not self.query_one("#btn-burn").disabled:
            await self.start_burn()

    def check_ready(self):
        # Enable burn button only if ISO file exists
        btn = self.query_one("#btn-burn", Button)
        lbl = self.query_one("#lbl-source", Label)
        
        if os.path.exists(ISO_FILE_PATH):
            btn.disabled = False
            lbl.update(f"✅ ISO Found: {ISO_FILE_PATH}")
            lbl.styles.color = "green"
        else:
            btn.disabled = True
            lbl.update(f"❌ ISO Missing: {ISO_FILE_PATH}")
            lbl.styles.color = "red"

    async def start_burn(self):
        target = self.query_one("#drive-selector").value
        if not target:
             self.app.notify("Please select a target drive first.", severity="error")
             return

        script_path = os.path.join(PROJECT_ROOT, "flash_usb.sh")
        
        description = f"Flashing Baseline OS to {target}..."
        risks = [
            f"ALL DATA on {target} will be PERMANENTLY ERASED.",
            "Selecting the wrong drive can lead to data loss.",
            "Please remove the USB drive after completion."
        ]
        undo = "There is no undo for data erased during flashing."

        # Use the app's safety gate
        await self.app.run_safe(
            cmd=["sudo", script_path, target], 
            safety_level=SafetyLevel.DANGER,
            tool_name=f"Flash {target}",
            description=description,
            risks=risks,
            undo=undo,
            on_approved=lambda: self.app.run_native_tool(
                cmd=["sudo", script_path, target],
                title="Writing image to USB..."
            )
        )
