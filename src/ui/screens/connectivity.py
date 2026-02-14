from textual.app import ComposeResult
from textual.widgets import Label, Button, Input, TabbedContent, TabPane, Static
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen, ModalScreen
from textual.binding import Binding
from ui.icons import Icons
import os

from ui.screens.network import NetworkScreen # Reuse logic or inherit? 
# Better to copy logic to avoid circular deps or confusion.
# We will reimplement the Network Tab using the code from network.py
# and add the new tabs.

from lib.secrets_store import get_store
import subprocess

class ConnectivityScreen(Static):
    """
    Unified Connectivity & Security Hub.
    Tabs:
    1. Network (WiFi/IP)
    2. Credentials (API Keys, Secrets)
    3. Security Tools (Wipe, Scan)
    """
    BINDINGS = [
        ("escape", "back", "Back"),
        ("f5", "refresh", "Refresh"),
    ]

    CSS = """
    #conn-header {
        text-align: center;
        background: $surface;
        color: $primary;
        text-style: bold;
        padding: 1;
        border-bottom: solid $primary;
    }
    .sec-section {
        margin: 1;
        padding: 1;
        border: solid #6272a4;
    }
    .cred-input {
        margin-bottom: 1;
    }
    """

    def compose(self) -> ComposeResult:
        from ui.icons import Icons
        yield Label(f"{Icons.LOCK} CONNECTIVITY & SECURITY", id="conn-header")
        
        with TabbedContent():
            # TAB 1: Network (Classic WiFi)
            with TabPane("Network"):
                yield Label("Active Connection:", classes="category-label")
                yield Label("Loading...", id="lbl-net-status")
                
                # We can reuse the WifiForm logic here or just a button to launch a "Wifi Wizard"
                # For Phase 5, let's keep it simple: Status + "Configure WiFi" button
                yield Button("Configure WiFi", id="btn-wifi", variant="primary")
                yield Label("\nAdvanced:", classes="category-label")
                yield Label("hostname: baseline-os")
                yield Label("mac-addr: aa:bb:cc:dd:ee:ff")

            # TAB 2: Credentials (Secrets Store)
            with TabPane("Credentials"):
                with Vertical(classes="sec-section"):
                    yield Label("🔑 SECURE STORAGE (AES-256)", classes="category-label")
                    yield Label("Status: LOCKED", id="lbl-store-status", classes="status-warn")
                    
                    with Horizontal(id="unlock-row"):
                        yield Input(placeholder="Master Password...", password=True, id="inp-master-pass")
                        yield Button("Unlock / Init", id="btn-unlock", variant="warning")
                
                with Vertical(id="secret-editor", disabled=True, classes="sec-section"):
                    yield Label("Gemini API Key:", classes="category-label")
                    yield Input(placeholder="AIza...", id="inp-gemini-key", password=True)
                    yield Button("Save Secret", id="btn-save-secret")

            # TAB 3: Security Tools
            with TabPane("Security"):
                 from ui.icons import Icons
                 yield Button(f"{Icons.SHIELD} Virus Scan (ClamAV)", id="btn-clamav", classes="menu-btn")
                 yield Button(f"{Icons.BROOM} Secure Disk Wipe (nwipe)", id="btn-nwipe", classes="menu-btn")
                 yield Button(f"{Icons.KEY} Reset Win Password (chntpw)", id="btn-chntpw", classes="menu-btn")

        with Container(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_store_status()
        self.refresh_net_status()

    def refresh_net_status(self):
        # Quick IP check
        try:
             res = subprocess.check_output(["ip", "a"], text=True)
             if "inet " in res:
                 self.query_one("#lbl-net-status").update(f"{Icons.SUCCESS} Connected (See IP details in terminal)")
                 self.query_one("#lbl-net-status").classes = "status-good"
             else:
                 self.query_one("#lbl-net-status").update(f"{Icons.FAILURE} Disconnected")
                 self.query_one("#lbl-net-status").classes = "status-error"
        except:
             pass

    def refresh_store_status(self):
        store = get_store()
        lbl = self.query_one("#lbl-store-status")
        editor = self.query_one("#secret-editor")
        
        if store.is_unlocked:
            lbl.update(f"{Icons.SUCCESS} UNLOCKED (RAM)")
            lbl.classes = "status-good"
            self.query_one("#unlock-row").disabled = True
            editor.disabled = False
            
            # Load existing
            key = store.get("gemini_api_key")
            if key:
                self.query_one("#inp-gemini-key").value = key
        else:
            lbl.update("🔒 LOCKED")
            lbl.classes = "status-warn"
            self.query_one("#unlock-row").disabled = False
            editor.disabled = True

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.app.switch_dashboard()
        elif btn == "btn-wifi":
            # Switch to the dedicated Network Screen (legacy) or open a modal?
            # Let's switch to the old NetworkScreen for full wifi control
            from ui.screens.network import NetworkScreen
            self.app.switch_content(NetworkScreen())
        elif btn == "btn-unlock":
            pwd = self.query_one("#inp-master-pass").value
            if pwd:
                store = get_store()
                if store.unlock(pwd):
                    self.notify("Store Unlocked")
                    self.refresh_store_status()
                else:
                    self.notify("Unlock Failed (Wrong Password or Corrupt)", severity="error")
        elif btn == "btn-save-secret":
            key = self.query_one("#inp-gemini-key").value
            if key:
                store = get_store()
                store.set("gemini_api_key", key)
                self.notify("API Key Saved Encrypted")
        elif btn == "btn-clamav":
            self.app.run_native_tool(["clamscan", "-r", "/"], "ClamAV Scan")
        elif btn == "btn-nwipe":
            self.app.run_native_tool(["nwipe"], "Secure Wipe (nwipe)")
        elif btn == "btn-chntpw":
            self.notify("Usage: chntpw -i /path/to/SAM", severity="information")
            self.app.run_native_tool(["chntpw", "--help"], "Windows Password Reset (chntpw)")
