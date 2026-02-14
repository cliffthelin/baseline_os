from textual.app import ComposeResult
from textual.widgets import Label, Button, Input, Static
from textual.containers import Vertical, Horizontal
from textual.screen import Screen
from lib.persistence import unlock_vault, is_vault_encrypted

class VaultUnlockScreen(Screen):
    """
    Screen to unlock the Persistence Vault if encrypted.
    """
    CSS = """
    VaultUnlockScreen {
        align: center middle;
        background: $background 80%;
    }
    
    #unlock-dialog {
        width: 60;
        height: auto;
        border: thick $primary;
        background: $surface;
        padding: 1 2;
    }
    
    .vault-title {
        text-align: center;
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }
    
    .warning-text {
        color: $warning;
        text-align: center;
        margin-bottom: 1;
    }
    
    Input {
        margin: 1 0;
    }
    
    #btn-unlock {
        width: 100%;
    }
    
    #btn-skip {
        width: 100%;
        margin-top: 1;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical(id="unlock-dialog"):
            yield Label("🔐 PERSISTENCE VAULT", classes="vault-title")
            
            # Warn text changes based on mode
            yield Label("This vault is protected by AES-256 encryption.", classes="warning-text", id="lbl-warn")
            
            yield Label("Username:", id="lbl-user", classes="hidden")
            yield Input(placeholder="Username", id="input-username", classes="hidden")
            
            yield Label("Passphrase:")
            inp = Input(placeholder="Passphrase", password=True, id="input-passphrase")
            inp.focus()
            yield inp
            
            # Actions
            yield Button("Unlock Vault", variant="success", id="btn-unlock")
            yield Button("Create New Vault", variant="primary", id="btn-create-mode", classes="secondary-action")
            yield Button("Skip (Start Temporary Session)", variant="error", id="btn-skip", classes="secondary-action")

    def on_button_pressed(self, event: Button.Pressed):
        bid = event.button.id
        if bid == "btn-unlock":
            self.action_submit()
        elif bid == "btn-create-mode":
            self.toggle_mode()
        elif bid == "btn-skip":
            self.notify("Starting in Temporary Session mode.", severity="warning")
            self.dismiss(False)

    def on_input_submitted(self, event: Input.Submitted):
        self.action_submit()

    def toggle_mode(self):
        """Switches between Unlock and Create modes."""
        btn_action = self.query_one("#btn-unlock", Button)
        btn_mode = self.query_one("#btn-create-mode", Button)
        inp_user = self.query_one("#input-username", Input)
        lbl_user = self.query_one("#lbl-user", Label)
        lbl_warn = self.query_one("#lbl-warn", Label)
        
        if btn_action.label == "Unlock Vault":
            # Switch to CREATE
            btn_action.label = "Create Vault"
            btn_action.variant = "primary"
            btn_mode.label = "Back to Unlock"
            inp_user.remove_class("hidden")
            lbl_user.remove_class("hidden")
            lbl_warn.update("Initialize a new encrypted vault for your user.")
            inp_user.focus()
        else:
            # Switch to UNLOCK
            btn_action.label = "Unlock Vault"
            btn_action.variant = "success"
            btn_mode.label = "Create New Vault"
            inp_user.add_class("hidden")
            lbl_user.add_class("hidden")
            lbl_warn.update("This vault is protected by AES-256 encryption.")
            self.query_one("#input-passphrase", Input).focus()

    def action_submit(self):
        passphrase = self.query_one("#input-passphrase", Input).value
        # Check Mode
        is_create = self.query_one("#btn-unlock", Button).label == "Create Vault"
        
        if is_create:
            username = self.query_one("#input-username", Input).value
            if not username or not passphrase:
                self.notify("Username and Passphrase are required!", severity="error")
                return
                
            from lib.persistence import create_vault
            if create_vault(username, passphrase):
                self.notify(f"Vault Created for {username}!", severity="success")
                self.dismiss(True)
            else:
                self.notify("Failed to create vault.", severity="error")
                
        else:
            # Unlock Mode
            if unlock_vault(passphrase):
                self.notify("Vault Unlocked Successfully", severity="success")
                self.dismiss(True)
            else:
                self.notify("Invalid Passphrase", severity="error")
                self.query_one("#input-passphrase", Input).value = ""
                self.query_one("#input-passphrase", Input).focus()
