from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import TextArea, Label, Button, Input
from textual.containers import Vertical, Horizontal
from textual.binding import Binding
import os

from lib import clipboard

class EditorScreen(Screen):
    """Full-featured Text Editor Screen for Baseline OS."""

    BINDINGS = [
        Binding("ctrl+s", "save", "Save"),
        Binding("ctrl+a", "save_as", "Save As"),
        Binding("ctrl+c", "copy_to_virtual", "Copy"),
        Binding("ctrl+v", "paste_from_virtual", "Paste"),
        Binding("escape", "back", "Back"),
    ]

    CSS = """
    #editor-area {
        height: 1fr;
        border: solid $primary-background;
        margin: 1 0;
    }

    .editor-header {
        text-align: center;
        text-style: bold;
        padding: 1;
        background: $surface;
        color: $accent;
        border-bottom: solid $primary;
    }

    .action-bar {
        height: 3;
        align: center middle;
        background: $surface;
        padding: 0 1;
    }

    #save-as-bar {
        height: 3;
        background: #6272a4;
        border: solid $primary;
        display: none;
        padding: 0 1;
    }
    
    #save-as-bar.visible {
        display: block;
    }
    """

    def __init__(self, path: str):
        super().__init__()
        self.path = path
        self.filename = os.path.basename(path)

    def compose(self) -> ComposeResult:
        yield Label(f"📝 EDITING: {self.path}", classes="editor-header", id="editor-header")
        
        # Determine language for syntax highlighting
        ext = os.path.splitext(self.path)[1].lower().lstrip(".")
        lang_map = {
            "py": "python",
            "sh": "bash",
            "bash": "bash",
            "json": "json",
            "yaml": "yaml",
            "yml": "yaml",
            "toml": "toml",
            "ini": "ini",
            "md": "markdown",
            "markdown": "markdown",
            "sql": "sql",
            "js": "javascript",
            "css": "css",
            "html": "html",
            "xml": "xml",
            "c": "c",
            "cpp": "cpp",
            "h": "cpp",
            "rs": "rust"
        }
        lang = lang_map.get(ext)
        
        yield TextArea(id="editor-area", language=lang, show_line_numbers=True)

        with Horizontal(id="save-as-bar"):
            yield Label("Save As: ")
            yield Input(placeholder="Enter full path...", id="inp-save-as")
            yield Button("Go", id="btn-save-as-go", variant="success")
            yield Button("Cancel", id="btn-save-as-cancel")

        with Horizontal(classes="action-bar"):
            yield Button("[Ctrl+S] Save", id="btn-save", variant="success")
            yield Button("[Ctrl+A] Save As", id="btn-save-as")
            yield Button("[Ctrl+C] Copy", id="btn-copy")
            yield Button("[Ctrl+V] Paste", id="btn-paste")
            yield Button("Exit", id="btn-back")

    def on_mount(self) -> None:
        area = self.query_one("#editor-area", TextArea)
        try:
            with open(self.path, "r") as f:
                area.load_text(f.read())
        except Exception as e:
            self.notify(f"Error loading file: {e}", severity="error")
        area.focus()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-save":
            self.action_save()
        elif event.button.id == "btn-save-as":
            self.action_save_as()
        elif event.button.id == "btn-save-as-go":
            self.perform_save_as()
        elif event.button.id == "btn-save-as-cancel":
            self.hide_save_as()
        elif event.button.id == "btn-copy":
            self.action_copy_to_virtual()
        elif event.button.id == "btn-paste":
            self.action_paste_from_virtual()
        elif event.button.id == "btn-back":
            self.action_back()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "inp-save-as":
            self.perform_save_as()

    def action_back(self):
        self.app.pop_screen()

    def action_save(self):
        area = self.query_one("#editor-area", TextArea)
        try:
            with open(self.path, "w") as f:
                f.write(area.text)
            self.notify(f"Saved: {self.filename}", severity="information")
        except Exception as e:
            self.notify(f"Save failed: {e}", severity="error")

    def action_save_as(self):
        bar = self.query_one("#save-as-bar")
        bar.add_class("visible")
        inp = self.query_one("#inp-save-as", Input)
        inp.value = self.path
        inp.focus()

    def hide_save_as(self):
        bar = self.query_one("#save-as-bar")
        bar.remove_class("visible")
        self.query_one("#editor-area").focus()

    def perform_save_as(self):
        new_path = self.query_one("#inp-save-as", Input).value
        if not new_path:
            self.notify("Path cannot be empty", severity="warning")
            return

        area = self.query_one("#editor-area", TextArea)
        try:
            # Ensure directory exists
            os.makedirs(os.path.dirname(new_path), exist_ok=True)
            with open(new_path, "w") as f:
                f.write(area.text)
            
            self.path = new_path
            self.filename = os.path.basename(new_path)
            self.query_one("#editor-header").update(f"📝 EDITING: {self.path}")
            self.notify(f"Saved As: {self.filename}", severity="information")
            self.hide_save_as()
        except Exception as e:
            self.notify(f"Save As failed: {e}", severity="error")

    def action_copy_to_virtual(self):
        """Copies selected text in TextArea to the universal virtual clipboard."""
        area = self.query_one("#editor-area", TextArea)
        selected_text = area.selected_text
        if selected_text:
            clipboard.set_text(selected_text)
            self.notify("Copied to Universal Clipboard")
        else:
            self.notify("No text selected", severity="warning")

    def action_paste_from_virtual(self):
        """Pastes text from the universal virtual clipboard into TextArea."""
        area = self.query_one("#editor-area", TextArea)
        pasted_text = clipboard.get_text()
        if pasted_text:
            area.replace(pasted_text, area.selection.start, area.selection.end)
            self.notify("Pasted from Universal Clipboard")
        else:
            self.notify("Universal Clipboard is empty", severity="warning")
