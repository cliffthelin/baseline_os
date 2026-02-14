from textual.app import ComposeResult
from textual.widgets import Static, Label, Button
from textual.containers import Container, Grid
from textual.screen import Screen

class ColorTest(Screen):
    CSS = """
    #color-grid {
        layout: grid;
        grid-size: 16;
        grid-gutter: 0 1;
        width: 100%;
        height: auto;
        padding: 1;
    }
    
    .color-box {
        height: 3;
        width: 100%;
        content-align: center middle;
        text-style: bold;
        border: solid rgba(255, 255, 255, 0.2);
    }
    """

    def compose(self) -> ComposeResult:
        yield Button("Back to Dashboard", id="back-btn", variant="primary")
        yield Label("256 Color Test Grid", classes="h1")
        
        with Container(id="color-grid"):
            for i in range(256):
                # Calculate contrast text color
                text_color = "white" if i < 7 or (i > 231 and i < 244) else "black"
                if i >= 232: # Grayscale ramp
                    text_color = "white" if i < 244 else "black"
                
                # Standard ANSI colors (0-15) need careful handling, but usually:
                if i == 0: text_color = "white"
                
                # Create the box with dynamic background color
                # We use Rich style syntax for color: "on color(i)"
                lbl = Label(str(i), classes="color-box")
                # lbl.styles.background = f"color({i})"  # Textual CSS parser error
                lbl.styles.background = "$surface"  # Use theme variable
                lbl.styles.color = text_color
                yield lbl

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "back-btn":
            self.app.pop_screen()
