"""Settings Screen - Clean, compact layout with keyboard shortcuts"""
from textual.app import ComposeResult
from textual.widgets import Label, Button, Static, Select, Input
from textual.containers import Vertical, Horizontal
from textual.binding import Binding
import os
import re
from ui.screens.files import FilesScreen
from ui.screens.theme_editor import ThemeEditorScreen
from ui.theme_manager import ThemeManager


class SettingsScreen(Static):
    """System Settings Screen - Compact Layout"""
    
    BINDINGS = [
        Binding("t", "open_theme", "Theme"),
        Binding("f", "cycle_font", "Font"),
        Binding("s", "cycle_size", "Size"),
        Binding("a", "apply_font", "Apply"),
    ]

    def __init__(self):
        super().__init__()
        self.theme_manager = ThemeManager()
    

    def compose(self) -> ComposeResult:
        with Vertical(classes="settings-container"):
            
            # AI Configuration Section
            with Horizontal(classes="setting-row"):
                yield Label(r"AI Provider:", classes="setting-label")
                yield Select(
                    [
                        ("Auto (Best Available)", "auto"),
                        ("Gemini CLI", "gemini"),
                        ("OpenCode", "opencode"),
                    ],
                    value="auto",
                    id="sel-ai-provider",
                    allow_blank=False
                )

            with Horizontal(classes="setting-row"):
                yield Label(r"AI API Key:", classes="setting-label")
                yield Input(placeholder="Paste Key Here", password=True, id="inp-api-key")

            # Backup Configuration Section
            with Horizontal(classes="setting-row"):
                yield Label(r"Auto-Save Chat:", classes="setting-label")
                yield Select(
                    [
                        ("1 Minute", "1"),
                        ("5 Minutes", "5"),
                        ("10 Minutes", "10"),
                        ("30 Minutes", "30"),
                        ("60 Minutes", "60"),
                        ("Disabled", "0"),
                    ],
                    value="5",
                    id="sel-backup-interval",
                    allow_blank=False
                )

            # Terminal Cache Settings
            with Horizontal(classes="setting-row"):
                yield Label("AI History Limit:", classes="setting-label")
                yield Select(
                    [
                        ("1000 Lines", "1000"),
                        ("2000 Lines", "2000"),
                        ("5000 Lines", "5000"),
                        ("10000 Lines (Default)", "10000"),
                        ("20000 Lines", "20000"),
                    ],
                    value="10000",
                    id="sel-ai-history",
                    allow_blank=False
                )

            with Horizontal(classes="setting-row"):
                yield Label("Term History Limit:", classes="setting-label")
                yield Select(
                    [
                        ("1000 Lines", "1000"),
                        ("5000 Lines", "5000"),
                        ("10000 Lines (Default)", "10000"),
                        ("20000 Lines", "20000"),
                        ("50000 Lines", "50000"),
                    ],
                    value="10000",
                    id="sel-term-history",
                    allow_blank=False
                )

            # Native Terminal Toggle
            with Horizontal(classes="setting-row"):
                yield Label("Use Native Terminal:", classes="setting-label")
                yield Select(
                    [
                        ("Integrated (Default)", "0"),
                        ("Native (Suspend UI)", "1"),
                    ],
                    value="0",
                    id="sel-native-term",
                    allow_blank=False
                )
            
            # Display Engine (GPU vs TUI)
            with Horizontal(classes="setting-row"):
                yield Label("Display Engine:", classes="setting-label")
                yield Select(
                    [
                        ("Auto (GPU/KMS)", "auto"),
                        ("Text Only (No GPU)", "tui"),
                    ],
                    value="auto",
                    id="sel-display-engine",
                    allow_blank=False
                )

            # Theme Section
            with Horizontal(classes="setting-row"):
                yield Label(r"\[T]heme:", classes="setting-label")
                current_theme = self.theme_manager.current_theme.get("name", "Unknown")
                yield Button(f"{current_theme}", id="btn-theme-editor", variant="primary")
            
            # Font Section  
            with Horizontal(classes="setting-row"):
                yield Label(r"\[F]ont:", classes="setting-label")
                yield Select(
                    [
                        ("Unifont (Built-in)", "unifont"),
                        ("DejaVu Sans Mono", "dejavu"),
                        ("Liberation Mono", "liberation"),
                        ("Ubuntu Mono", "ubuntu"),
                        ("Noto Mono", "noto"),
                    ],
                    value="unifont",
                    id="sel-font-engine",
                    allow_blank=False
                )
            
            with Horizontal(classes="setting-row"):
                yield Label(r"\[S]ize of Font:", classes="setting-label")
                yield Select(
                    [
                        ("10", "10"),
                        ("12", "12"),
                        ("14", "14"),
                        ("16", "16"),
                        ("24", "24"),
                    ],
                    value="12",
                    id="sel-font-size",
                    allow_blank=False
                )

            # Apply Action
            with Horizontal(classes="action-row"):
                yield Button(r"\[A]pply and Restart", id="btn-restart-ui", variant="success")

    def on_mount(self) -> None:
        """Load current settings"""
        try:
            from lib.persistence import get_setting
            
            # Load AI Settings
            val_provider = get_setting("ai_provider", "auto")
            self.query_one("#sel-ai-provider").value = val_provider
            
            val_key = get_setting("ai_api_key", "")
            self.query_one("#inp-api-key").value = val_key
            
            # Load Backup Settings
            val_interval = str(get_setting("chat_backup_interval", "5"))
            self.query_one("#sel-backup-interval").value = val_interval

            # Load History Settings
            ai_hist = str(get_setting("ai_history_limit", "10000"))
            term_hist = str(get_setting("term_history_limit", "10000"))
            native_term = str(get_setting("use_native_term", "0"))
            disp_mode = str(get_setting("display_engine", "auto"))
            
            # Safe set (options must exist)
            try:
                self.query_one("#sel-ai-history").value = ai_hist
                self.query_one("#sel-term-history").value = term_hist
                self.query_one("#sel-native-term").value = native_term
                self.query_one("#sel-display-engine").value = disp_mode
            except:
                pass

            # Load Font Settings
            from lib.display_manager import get_kmscon_args_from_vault
            args = get_kmscon_args_from_vault()
            
            if "--font-engine=pango" in args:
                self.query_one("#sel-font-engine").value = "pango"
            elif "--font-engine=unifont" in args:
                self.query_one("#sel-font-engine").value = "unifont"
            
            size_match = re.search(r"--font-size=(\d+)", args)
            if size_match:
                size = size_match.group(1)
                if size in ["10", "12", "14", "16", "24"]:
                    self.query_one("#sel-font-size").value = size
        except Exception:
            pass

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-reboot":
            self.action_reboot()
        elif event.button.id == "btn-restart-ui":
            self.action_apply_settings()
        elif event.button.id == "btn-credits":
            self.app.switch_content(FilesScreen(path="/app/docs"))
        elif event.button.id == "btn-theme-editor":
            self.action_open_theme()

    def action_open_theme(self) -> None:
        """Open theme selector"""
        self.app.push_screen(ThemeEditorScreen())

    def action_cycle_font(self) -> None:
        """Cycle through font options"""
        sel = self.query_one("#sel-font-engine")
        fonts = ["unifont", "dejavu", "liberation", "ubuntu", "noto"]
        try:
            idx = fonts.index(sel.value)
            idx = (idx + 1) % len(fonts)
            sel.value = fonts[idx]
        except ValueError:
            sel.value = "unifont"

    def action_cycle_size(self) -> None:
        """Cycle through font sizes"""
        sel = self.query_one("#sel-font-size")
        sizes = ["10", "12", "14", "16", "24"]
        try:
            idx = sizes.index(sel.value)
            idx = (idx + 1) % len(sizes)
            sel.value = sizes[idx]
        except ValueError:
            sel.value = "12"

    def action_credits(self) -> None:
        """Show credits/docs"""
        self.app.switch_content(FilesScreen(path="/app/docs"))

    def action_apply_settings(self) -> None:
        """Apply all settings and restart"""
        from lib.persistence import set_setting
        
        # Save AI Settings
        set_setting("ai_provider", self.query_one("#sel-ai-provider").value)
        set_setting("ai_api_key", self.query_one("#inp-api-key").value)
        
        # Save Backup Settings
        try:
            interval = int(self.query_one("#sel-backup-interval").value)
            set_setting("chat_backup_interval", interval)
        except:
            set_setting("chat_backup_interval", 5)

        # Save History Settings
        set_setting("ai_history_limit", self.query_one("#sel-ai-history").value)
        set_setting("term_history_limit", self.query_one("#sel-term-history").value)
        set_setting("use_native_term", self.query_one("#sel-native-term").value)
        set_setting("display_engine", self.query_one("#sel-display-engine").value)

        # Save Font Settings via Display Manager (Vault)
        from lib.display_manager import save_kmscon_args_to_vault, apply_kmscon_settings, restart_display_engine
        
        font_sel = self.query_one("#sel-font-engine").value
        size = self.query_one("#sel-font-size").value
        
        # Map selection to font engine and name
        font_map = {
            "unifont": ("unifont", None),
            "dejavu": ("pango", "DejaVu Sans Mono"),
            "liberation": ("pango", "Liberation Mono"),
            "ubuntu": ("pango", "Ubuntu Mono"),
            "noto": ("pango", "Noto Mono"),
        }
        
        engine, font_name = font_map.get(font_sel, ("unifont", None))
        
        try:
            # 1. Save to Vault
            save_kmscon_args_to_vault(engine, size, font_name)
            
            # 2. Apply to Runtime Config
            apply_kmscon_settings()
            
            # 3. Restart if active
            success, msg = restart_display_engine()
            
            if success:
                self.notify("Settings Saved. " + msg)
            else:
                self.notify("Settings Saved to Vault.", severity="information") 
                self.notify("Note: " + msg, severity="warning")
                
        except Exception as e:
            self.notify(f"Error: {e}", severity="error")

    def action_reboot(self) -> None:
        """Reboot system"""
        os.system("reboot")
