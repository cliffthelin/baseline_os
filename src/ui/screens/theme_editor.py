"""Theme Selector - Choose from 20 preset dark themes"""
from textual.app import ComposeResult
from textual.screen import Screen
from textual.containers import Vertical, Horizontal
from textual.widgets import Button, Label, Static, ListView, ListItem
from textual.binding import Binding
from ui.theme_manager import ThemeManager
from ui.theme_presets import THEME_PRESETS
from ui.screens.theme_live import ThemeLiveEditor
import os

class ThemeListItem(ListItem):
    """Custom list item with Status | Name | Color Swatches"""
    
    def __init__(self, name: str, colors: dict, preset_id: str, is_active: bool = False, is_chosen: bool = False):
        super().__init__(id=f"theme-{preset_id}", classes="theme-item")
        self.theme_name = name
        self.theme_colors = colors
        self.is_active = is_active
        self.is_chosen = is_chosen
        
        if is_chosen:
            self.add_class("-chosen")
    
    def compose(self) -> ComposeResult:
        with Horizontal(classes="theme-list-row"):
            # Column 1: Status Marker (Current)
            marker = "● Current" if self.is_active else ""
            yield Label(marker, classes="col-status")
            
            # Column 2: Checkmark (Chosen for Apply)
            check = "✔" if self.is_chosen else ""
            yield Label(check, classes="col-check")

            # Column 3: Name
            yield Label(self.theme_name, classes="col-name")
            
            # Column 4: Color Swatches
            with Horizontal(classes="col-colors"):
                for role in ["background", "surface", "primary", "secondary", "accent", "success", "warning", "error"]:
                    color_val = self.theme_colors.get(role, "#000000")
                    swatch = Static("  ", classes="color-swatch")
                    swatch.styles.background = color_val
                    yield swatch

class ThemeEditorScreen(Screen):
    # ... (Bindings/CSS updates below) ...
    CSS = """
    ThemeEditorScreen {
        align: center middle;
        background: $background;
    }
    #selector-container {
        width: 100;
        height: 30;
        border: solid $primary;
        background: $surface;
        padding: 1;
    }
    .section-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
        text-align: center;
    }
    #theme-list {
        height: 1fr;
        border: solid $primary-background;
        margin: 1 0;
        background: $surface;
    }
    
    .theme-item {
        height: 3;
        padding: 0;
        background: $surface;
    }
    .theme-item:hover {
        background: $surface-lighten-1;
    }
    /* Cursor Highlight */
    .theme-item.-selected {
        background: $primary-darken-1;
    }
    /* Chosen Selection */
    .theme-item.-chosen {
        border-left: thick $success;
        background: $primary-darken-2;
    }
    
    .theme-list-row {
        height: 3;
        align: left middle;
        padding-left: 1;
    }
    
    .col-status {
        width: 12;
        color: $primary;
        text-style: bold;
        content-align: center middle;
    }
    
    .col-check {
        width: 4;
        color: $success;
        text-style: bold;
        content-align: center middle;
    }

    .col-name {
        width: 35;
        color: $foreground;
        text-style: bold;
        content-align: left middle;
    }
    
    .col-colors {
        width: 1fr;
        height: 3;
        align: left middle;
    }
    
    .color-swatch {
        width: 4;
        height: 1;
        margin-right: 1;
        border: none;
    }
    #controls-area {
        height: 3;
        margin-top: 1;
        align: center middle;
    }
    #controls-area Button {
        margin: 0 1;
    }
    """

    def __init__(self):
        super().__init__()
        self.theme_manager = ThemeManager()
        self.all_themes = self.theme_manager.get_all_themes()
        self.theme_ids = sorted(
            self.all_themes.keys(),
            key=lambda k: self.all_themes[k]["name"].lower()
        )
        
        self.selected_index = 0
        self.chosen_theme_id = None
        
        # Determine current active theme
        current_colors = self.theme_manager.current_theme.get("colors")
        if current_colors:
            for i, tid in enumerate(self.theme_ids):
                if self.all_themes[tid]["colors"].get("primary") == current_colors.get("primary"):
                    self.selected_index = i
                    self.chosen_theme_id = tid # Pre-select current
                    break

    def compose(self) -> ComposeResult:
        with Vertical(id="selector-container"):
            yield Label("THEME SELECTOR", classes="section-title")
            
            with ListView(id="theme-list", initial_index=self.selected_index):
                for i, tid in enumerate(self.theme_ids):
                    theme = self.all_themes[tid]
                    is_active = (i == self.selected_index) # This logic is slightly loose if we sort differently but works for now as 'Current'
                    # Better: check if tid == self.chosen_theme_id if we want that to span init? 
                    # No, initial chosen IS active.
                    
                    # Wait, if we change chosen, is_active stays same.
                    # We need to know which is ACTUAL active.
                    # Let's verify 'is_active' against ThemeManager state or just use the pre-calced index.
                    
                    # Re-calc is_active based on manager
                    real_active = False
                    current_colors = self.theme_manager.current_theme.get("colors")
                    if current_colors and theme["colors"].get("primary") == current_colors.get("primary"):
                        real_active = True
                        
                    is_chosen = (tid == self.chosen_theme_id)
                    yield ThemeListItem(theme["name"], theme["colors"], tid, is_active=real_active, is_chosen=is_chosen)
            
            with Horizontal(id="controls-area"):
                yield Button("[bold]S[/]ave & Apply", variant="success", id="btn-apply")
                yield Button("[bold]C[/]ancel", variant="error", id="btn-cancel")
                yield Button("[bold]E[/]ditor", variant="primary", id="btn-create")

    def on_list_view_selected(self, event: ListView.Selected) -> None:
        """Handle Toggle Logic"""
        if not event.item or not event.item.id:
            return
            
        tid = event.item.id[6:] # "theme-ID"
        
        if tid == self.chosen_theme_id:
            # Deselect
            self.chosen_theme_id = None
        else:
            # Select
            self.chosen_theme_id = tid
            
        # Refresh List Items (Inefficient but robust for UI state update)
        # Textual doesn't support easy partial refresh of item content without compose logic or reactive.
        # We will manually update the classes/widgets of items.
        
        # Iterate all items
        list_view = self.query_one("#theme-list")
        for item in list_view.children:
            if isinstance(item, ThemeListItem):
                item_tid = item.id[6:]
                is_chosen = (item_tid == self.chosen_theme_id)
                
                # Update visual checkmark
                check_label = item.query_one(".col-check")
                check_label.update("✔" if is_chosen else "")
                
                # Update class
                item.set_class(is_chosen, "-chosen")
                item.is_chosen = is_chosen

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-apply":
            self.apply_theme()
        elif event.button.id == "btn-cancel":
            self.action_cancel()
        elif event.button.id == "btn-create":
            # Restore Theme Creator
            self.app.push_screen(ThemeLiveEditor())

    def apply_theme(self) -> None:
        """Apply the CHOSEN theme"""
        if not self.chosen_theme_id:
            self.notify("No theme selected.", severity="warning")
            return

        theme = self.all_themes[self.chosen_theme_id]
        
        self.theme_manager.current_theme = theme
        self.theme_manager.persist_session()
        self.theme_manager.generate_tcss()
        
        self.notify(f"Theme '{theme['name']}' applied.")
        
        try:
            self.app.action_reload_theme()
        except:
            pass
            
        # Exit immediately
        self.app.pop_screen()

    def action_apply(self) -> None:
        self.apply_theme()

    def action_cancel(self) -> None:
        self.app.pop_screen()
    
    def action_move_up(self) -> None:
        self.query_one("#theme-list").action_cursor_up()
        
    def action_move_down(self) -> None:
        self.query_one("#theme-list").action_cursor_down()
