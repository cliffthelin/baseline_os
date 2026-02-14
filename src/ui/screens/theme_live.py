from textual.app import ComposeResult
from textual.screen import Screen
from textual.containers import Vertical, Horizontal, Grid, Container
from textual.widgets import Button, Label, Static, Input, RadioSet, RadioButton
from textual.binding import Binding
from ui.theme_manager import ThemeManager
import re

class ThemeLiveEditor(Screen):
    """
    Live Theme Editor with RGB sliders and instant preview.
    """
    BINDINGS = [
        ("escape", "cancel", "Cancel"),
        ("ctrl+s", "save", "Save Theme"),
    ]

    CSS = """
    ThemeLiveEditor {
        align: center middle;
        background: $surface-darken-1;
    }

    #editor-container {
        width: 95%;
        height: 95%;
        background: $surface;
        border: solid $primary;
        padding: 1;
        layout: grid;
        grid-size: 2;
        grid-columns: 1fr 2fr;
    }

    /* Left Panel: Controls */
    #controls-panel {
        height: 100%;
        border-right: solid $primary-background;
        padding-right: 1;
    }

    .section-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    .mt-1 {
        margin-top: 1;
    }

    #color-selector {
        height: auto;
        margin-bottom: 2;
        background: #6272a4;
        padding: 1;
    }

    .slider-row {
        height: 3;
        margin-bottom: 1;
    }
    
    .slider-label {
        width: 4;
    }

    /* Mock Slider visualization using buttons for now as Slider widget might be new/unavailable */
    /* Actually we can use Input for numbers or simple buttons +/- */
    .color-adjuster {
        width: 100%;
        height: auto;
    }
    
    .rgb-input {
        width: 8;
    }

    /* Right Panel: Preview */
    #preview-panel {
        height: 100%;
        padding-left: 1;
    }

    #preview-box {
        border: solid $accent;
        padding: 1;
        background: $background; /* Uses the LIVE theme background */
    }

    .preview-header {
        background: $surface;
        color: $text;
        padding: 1;
        margin-bottom: 1;
    }
    
    .preview-text-primary {
        /* Color set in refresh_preview */
    }
    .preview-text-secondary {
        /* Color set in refresh_preview */
    }
    
    .preview-code {
         padding: 1;
         margin: 1;
    }

    .preview-btn {
        margin: 1;
    }
    """

    def __init__(self, initial_colors: dict = None):
        super().__init__()
        self.theme_manager = ThemeManager()
        # Start with provided colors or current theme colors
        if initial_colors:
            self.current_colors = initial_colors.copy()
        else:
            self.current_colors = self.theme_manager.current_theme["colors"].copy()
        
        # Working state
        self.selected_var = "primary" # The color currently being edited
        
    def compose(self) -> ComposeResult:
        with Container(id="editor-container"):
            
            # --- LEFT: CONTROLS ---
            with Vertical(id="controls-panel"):
                yield Label("🎨 LIVE EDITOR", classes="section-title")
                
                yield Label("1. Select Color to Edit:", classes="section-title")
                with RadioSet(id="color-radio"):
                    yield RadioButton("Primary Color", value=True, id="rad-primary")
                    yield RadioButton("Secondary Color", id="rad-secondary")
                    yield RadioButton("Background", id="rad-background")
                    yield RadioButton("Surface", id="rad-surface")
                    yield RadioButton("Accent", id="rad-accent")
                    yield RadioButton("Success", id="rad-success")
                    yield RadioButton("Error", id="rad-error")

                yield Label("2. Adjust Values (RGB / Hex):", classes="section-title mt-1")
                
                # Simple Hex Input
                yield Label("Hex Code:")
                yield Input(placeholder="#RRGGBB", id="inp-hex")
                
                # RGB Sliders ( Simulated with Input for precision )
                with Grid(id="rgb-grid"): # Removed inline style
                    # We defined CSS for #editor-container but not this inner grid.
                    pass 
                # Re-doing the grid part cleanly:
                
                yield Label("Red (0-255):", classes="slider-label mt-1")
                yield Input("0", id="inp-r", type="integer")
                
                yield Label("Green (0-255):", classes="slider-label mt-1")
                yield Input("0", id="inp-g", type="integer")
                
                yield Label("Blue (0-255):", classes="slider-label mt-1")
                yield Input("0", id="inp-b", type="integer")

                yield Button("Update Preview", id="btn-update", variant="primary", classes="mt-1")
                yield Button("Save Theme As...", id="btn-save", variant="success", classes="mt-1")
                yield Button("Cancel", id="btn-cancel", variant="error", classes="mt-1")


            # --- RIGHT: PREVIEW ---
            with Vertical(id="preview-panel"):
                yield Label("PREVIEW (Live)", classes="section-title")
                
                # This container uses the generic CSS variables which we will inject
                with Container(id="preview-box"):
                    yield Label("Window Header", classes="preview-header")
                    yield Label("This is normal text on the background.")
                    yield Label("This is primary colored text.", classes="preview-text-primary")
                    yield Label("This is secondary colored text.", classes="preview-text-secondary")
                    
                    with Horizontal(classes="mt-1"):
                         yield Button("Primary Button", variant="primary", classes="preview-btn")
                         yield Button("Success", variant="success", classes="preview-btn")
                         yield Button("Error", variant="error", classes="preview-btn")
                         
                    yield Static("Code Block / Surface Area", classes="preview-code")

    def on_mount(self):
        self.update_inputs_from_selection()
        # self.query_one("#rgb-grid").styles.grid_size_columns = 2 ... if needed, but simple vertical Flow is fine for now
        self.refresh_preview()

    def on_radio_set_changed(self, event: RadioSet.Changed):
        # Map label to var name
        # RadioButton id is rad-NAME
        rid = event.pressed.id
        self.selected_var = rid.replace("rad-", "")
        self.update_inputs_from_selection()

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-cancel":
            self.app.pop_screen()
        elif btn == "btn-update":
            self.update_color_from_inputs()
        elif btn == "btn-save":
            self.save_theme_dialog()

    def update_inputs_from_selection(self):
        """Populate Hex/RGB inputs based on creating selected color."""
        hex_color = self.current_colors.get(self.selected_var, "#000000")
        
        self.query_one("#inp-hex").value = hex_color
        
        # Parse Hex to RGB
        try:
            h = hex_color.lstrip('#')
            rgb = tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
            self.query_one("#inp-r").value = str(rgb[0])
            self.query_one("#inp-g").value = str(rgb[1])
            self.query_one("#inp-b").value = str(rgb[2])
        except:
            pass

    def update_color_from_inputs(self):
        """Read RGB inputs and update current_colors."""
        try:
            r = int(self.query_one("#inp-r").value)
            g = int(self.query_one("#inp-g").value)
            b = int(self.query_one("#inp-b").value)
            
            # Clamp
            r = max(0, min(255, r))
            g = max(0, min(255, g))
            b = max(0, min(255, b))
            
            hex_val = f"#{r:02x}{g:02x}{b:02x}"
            
            # Update storage
            self.current_colors[self.selected_var] = hex_val
            
            # Update Hex Input to match
            self.query_one("#inp-hex").value = hex_val
            
            self.refresh_preview()
            
        except ValueError:
            self.notify("Invalid RGB values", severity="error")

    def refresh_preview(self):
        """Inject CSS variables into the preview box scope."""
        
        # Let's try direct style manipulation for the preview elements
        box = self.query_one("#preview-box")
        box.styles.background = self.current_colors.get("background")
        
        # Preview Header
        self.query_one(".preview-header").styles.background = self.current_colors.get("surface")
        self.query_one(".preview-header").styles.color = self.current_colors.get("foreground", "#ffffff")
        
        # Preview Text
        self.query_one(".preview-text-primary").styles.color = self.current_colors.get("primary")
        self.query_one(".preview-text-secondary").styles.color = self.current_colors.get("secondary")
        
        # Code block
        code = self.query_one(".preview-code")
        code.styles.background = self.current_colors.get("surface")
        code.styles.color = self.current_colors.get("foreground")
        
        # Buttons
        # We can't easily change the 'primary' variant color without CSS reloading.
        # So we will set background directly to mimic.
        for btn in self.query(".preview-btn"):
            if "primary" in btn.classes or "variant-primary" in str(btn.variant):
                 btn.styles.background = self.current_colors.get("primary")
                 btn.styles.color = self.current_colors.get("background") # Contrast?
            elif "success" in btn.classes or "variant-success" in str(btn.variant):
                 btn.styles.background = self.current_colors.get("success")
            elif "error" in btn.classes or "variant-error" in str(btn.variant):
                 btn.styles.background = self.current_colors.get("error")
                 
        self.notify("Preview Updated")

    def save_theme_dialog(self):
        """Simulate a dialog by replacing controls with save input."""
        # For MVP, just use an input prompt or reuse a field
        # Lets use the Hex input area as a name input temporary hack or pop a modal?
        # Pop a modal is better but Input Dialog is not standard component made yet.
        # We'll switch the Title Label to instructions and use Hex input for Name.
        
        self.app.push_screen(SaveThemeScreen(self.current_colors, self.theme_manager))

class SaveThemeScreen(Screen):
    """Small modal to name the theme."""
    CSS = """
    SaveThemeScreen {
        align: center middle;
        background: 50% $surface;
    }
    #dialog {
        width: 60;
        height: auto;
        padding: 2;
        background: $surface;
        border: solid $primary;
    }
    """
    
    def __init__(self, colors, manager):
        super().__init__()
        self.colors = colors
        self.manager = manager
        
    def compose(self) -> ComposeResult:
        with Vertical(id="dialog"):
            yield Label("💾 Save Custom Theme")
            yield Label("Enter unique name:")
            yield Input(placeholder="My Cool Theme", id="inp-name")
            yield Button("Save", id="btn-confirm", variant="success")
            yield Button("Cancel", id="btn-cancel", variant="error")
            
    def on_button_pressed(self, event):
        if event.button.id == "btn-cancel":
            self.app.pop_screen()
        elif event.button.id == "btn-confirm":
            name = self.query_one("#inp-name").value.strip()
            if name:
                self.manager.save_theme(name, self.colors)
                self.app.pop_screen() # Close Dialog
                self.app.pop_screen() # Close Editor
                self.app.notify(f"Theme '{name}' saved! It is now available in the selector.")
            else:
                 self.app.notify("Name cannot be empty!", severity="error")
