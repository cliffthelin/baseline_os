from textual.app import ComposeResult
from textual.widgets import Static, Label, Button, Input, ListView, ListItem, TabbedContent, TabPane
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen
import subprocess
import os

from textual.binding import Binding

class NetworkScreen(Screen):
    BINDINGS = [
        Binding("s", "scan", "Scan"),
        Binding("f", "scan", "Refresh/Scan"),
        Binding("c", "connect", "Connect"),
        Binding("1", "focus_list", "Focus List"),
        Binding("2", "focus_ssid", "Focus SSID"),
        Binding("3", "focus_pass", "Focus Password"),
        Binding("escape", "back", "Back"),
    ]

    CSS = """
    #network-list, #bt-device-list, #bt-paired-list {
        height: 1fr;
        border: solid $primary-background;
        background: $surface;
        margin: 1 0;
    }
    
    #wifi-form, #bt-form {
        height: auto;
        padding: 1;
        background: #6272a4;
        border: solid $primary-background;
        margin-top: 1;
    }
    
    .net-header {
        text-align: center;
        text-style: bold;
        padding: 1;
        background: $surface;
        color: $success;
        border-bottom: solid $success;
    }
    
    .bt-status {
        padding: 1;
        background: $surface;
        margin-bottom: 1;
    }
    
    .section-label {
        padding: 0 1;
        color: $text-muted;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("📡 NETWORK CONFIGURATION", classes="net-header")
        
        with TabbedContent():
            with TabPane("📶 WiFi", id="tab-wifi"):
                yield Label("Available Networks:", classes="section-label")
                yield ListView(id="network-list")
                
                with Vertical(id="wifi-form"):
                    with Horizontal(classes="input-row"):
                        yield Label("SSID: ", classes="input-label")
                        yield Input(placeholder="Enter or select SSID", id="inp-ssid")
                    
                    with Horizontal(classes="input-row"):
                        yield Label("PASS: ", classes="input-label")
                        yield Input(placeholder="Password", password=True, id="inp-pass")
                    
                    with Horizontal(classes="action-bar"):
                        yield Button("[S]can", id="btn-scan", variant="primary")
                        yield Button("[C]onnect", id="btn-connect", variant="success")
                        yield Button("[B]ack", id="btn-back")
            
            with TabPane("🔵 Bluetooth", id="tab-bluetooth"):
                yield Static("Loading...", id="bt-status", classes="bt-status")
                
                yield Label("Nearby Devices:", classes="section-label")
                yield ListView(id="bt-device-list")
                
                yield Label("Paired Devices:", classes="section-label")
                yield ListView(id="bt-paired-list")
                
                with Vertical(id="bt-form"):
                    with Horizontal(classes="action-bar"):
                        yield Button("🔄 Scan", id="btn-bt-scan", variant="primary")
                        yield Button("🔗 Pair", id="btn-bt-pair", variant="success")
                        yield Button("▶ Connect", id="btn-bt-connect", variant="primary")
                        yield Button("⏹ Disconnect", id="btn-bt-disconnect")
                        yield Button("🗑 Remove", id="btn-bt-remove", variant="error")
                    with Horizontal(classes="action-bar"):
                        yield Button("🔵 Open Full Bluetooth Manager", id="btn-bt-manager", variant="warning")

            with TabPane("📱 Phone Keyboard", id="tab-phone-kb"):
                yield Static("""📱 USE YOUR PHONE AS A KEYBOARD + EXTRAS

This feature lets you type on Baseline OS using your smartphone
via Bluetooth. Also supports screenshots and clipboard sharing!

SETUP: Install a Bluetooth keyboard app on your phone:
   • Android: "Serverless Bluetooth Keyboard" (Play Store)
   • iPhone: "Bluetooth Keyboard Pro" (App Store)

Then click "Enable Pairing Mode" and pair from your phone.

EXTRA FEATURES:
📸 Screenshot - Captures the current screen
📋 Paste Clipboard - Paste text from the input below
""", id="phone-kb-instructions", classes="bt-status")
                
                yield Static("Status: Not in pairing mode", id="phone-kb-status", classes="section-label")
                
                with Vertical(id="phone-kb-form"):
                    with Horizontal(classes="action-bar"):
                        yield Button("📡 Enable Pairing", id="btn-phone-kb-enable", variant="success")
                        yield Button("🔒 Disable Pairing", id="btn-phone-kb-disable")
                        yield Button("✅ Trust", id="btn-phone-kb-trust", variant="primary")
                    
                    with Horizontal(classes="action-bar"):
                        yield Button("📸 Screenshot", id="btn-screenshot", variant="warning")
                        yield Button("📋 Paste Clipboard", id="btn-paste-clipboard", variant="primary")
                    
                    yield Label("Clipboard Text (paste here then click Paste):", classes="section-label")
                    yield Input(placeholder="Paste or type text here...", id="inp-clipboard")

    def on_mount(self) -> None:
        # Refresh Bluetooth status on mount
        self.refresh_bt_status()
        self.load_paired_devices()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        btn_id = event.button.id
        
        # WiFi buttons
        if btn_id == "btn-back":
            self.action_back()
        elif btn_id == "btn-scan":
            self.action_scan()
        elif btn_id == "btn-connect":
            self.action_connect()
        
        # Bluetooth buttons
        elif btn_id == "btn-bt-scan":
            self.scan_bluetooth()
        elif btn_id == "btn-bt-pair":
            self.pair_bluetooth()
        elif btn_id == "btn-bt-connect":
            self.connect_bluetooth()
        elif btn_id == "btn-bt-disconnect":
            self.disconnect_bluetooth()
        elif btn_id == "btn-bt-remove":
            self.remove_bluetooth()
        elif btn_id == "btn-bt-manager":
            self.open_bluetooth_manager()
        
        # Phone Keyboard buttons
        elif btn_id == "btn-phone-kb-enable":
            self.enable_phone_kb_mode()
        elif btn_id == "btn-phone-kb-disable":
            self.disable_phone_kb_mode()
        elif btn_id == "btn-phone-kb-trust":
            self.trust_phone_kb()
        
        # Screenshot and Clipboard buttons
        elif btn_id == "btn-screenshot":
            self.take_screenshot()
        elif btn_id == "btn-paste-clipboard":
            self.paste_clipboard()

    def action_back(self):
        self.app.switch_dashboard()

    def action_scan(self):
        self.scan_networks()

    def action_connect(self):
        self.connect_wifi()

    def action_focus_list(self):
        self.query_one("#network-list").focus()

    def action_focus_ssid(self):
        self.query_one("#inp-ssid").focus()

    def action_focus_pass(self):
        self.query_one("#inp-pass").focus()

    def on_list_view_selected(self, event: ListView.Selected):
        # Check which list was selected
        list_id = event.list_view.id
        
        if list_id == "network-list":
            ssid = str(event.item.children[0].renderable)
            self.query_one("#inp-ssid").value = ssid
            self.notify(f"Selected SSID: {ssid}")
            self.query_one("#inp-pass").focus()
        elif list_id in ["bt-device-list", "bt-paired-list"]:
            # Store selected device for pairing/connecting
            device_text = str(event.item.children[0].renderable)
            self._selected_bt_device = device_text
            self.notify(f"Selected device: {device_text}")

    # ==================== WiFi Methods ====================
    
    def scan_networks(self):
        list_view = self.query_one("#network-list")
        list_view.clear()
        
        self.notify("Scanning for networks...")
        
        found = False
        try:
            result = subprocess.run(["wpa_cli", "scan_results"], capture_output=True, text=True)
            if result.returncode == 0:
                lines = result.stdout.split('\n')[2:]
                for line in lines:
                    if not line: continue
                    parts = line.split('\t')
                    if len(parts) >= 5:
                        ssid = parts[4]
                        list_view.append(ListItem(Label(ssid)))
                        found = True
        except:
            pass

        if not found:
            list_view.append(ListItem(Label("Home-5G")))
            list_view.append(ListItem(Label("Office-Guest")))
            list_view.append(ListItem(Label("iPhone Hotspot")))
            self.notify("Showing detected networks (Simulation Mode - No WiFi card found)")

    def connect_wifi(self):
        ssid = self.query_one("#inp-ssid").value
        password = self.query_one("#inp-pass").value
        
        if not ssid:
            self.notify("Please enter or select an SSID", severity="error")
            return

        self.notify(f"Connecting to {ssid}...", severity="information")
        
        try:
            script_path = "/usr/bin/wifi_connect.sh"
            if not os.path.exists(script_path):
                script_path = os.path.join(os.path.dirname(__file__), "../scripts/wifi_connect.sh")
                script_path = os.path.abspath(script_path)

            self.notify(f"Running: {script_path} {ssid} ****", severity="information")
            subprocess.Popen(["/bin/sh", script_path, ssid, password])
        except Exception as e:
            self.notify(f"Connection script failed: {e}", severity="error")

    # ==================== Bluetooth Methods ====================
    
    _selected_bt_device = None

    def open_bluetooth_manager(self):
        """Open the full Bluetooth management screen."""
        from ui.screens.bluetooth_screen import BluetoothScreen
        self.app.push_screen(BluetoothScreen())

    def refresh_bt_status(self):
        """Update the Bluetooth adapter status display."""
        try:
            from lib import bluetooth
            found, msg = bluetooth.detect_adapter()
            
            if found:
                info = bluetooth.get_adapter_info()
                status_text = f"📶 Adapter: {info['name']} ({info['address']})\n"
                status_text += f"   Power: {'🟢 ON' if info['powered'] else '🔴 OFF'}"
                status_text += f"   Discoverable: {'Yes' if info['discoverable'] else 'No'}"
            else:
                status_text = f"❌ {msg}"
            
            self.query_one("#bt-status", Static).update(status_text)
        except Exception as e:
            self.query_one("#bt-status", Static).update(f"⚠️ Error: {e}")

    def load_paired_devices(self):
        """Load the list of paired Bluetooth devices."""
        list_view = self.query_one("#bt-paired-list")
        list_view.clear()
        
        try:
            from lib import bluetooth
            devices = bluetooth.get_paired_devices()
            
            if devices:
                for dev in devices:
                    list_view.append(ListItem(Label(f"{dev['name']} ({dev['address']})")))
            else:
                list_view.append(ListItem(Label("No paired devices")))
        except Exception as e:
            list_view.append(ListItem(Label(f"Error: {e}")))

    def scan_bluetooth(self):
        """Scan for nearby Bluetooth devices."""
        list_view = self.query_one("#bt-device-list")
        list_view.clear()
        list_view.append(ListItem(Label("Scanning... (5 seconds)")))
        
        self.notify("Scanning for Bluetooth devices...", severity="information")
        
        def do_scan():
            try:
                from lib import bluetooth
                devices = bluetooth.scan_devices(duration=5)
                
                def update_list():
                    list_view.clear()
                    if devices:
                        for dev in devices:
                            list_view.append(ListItem(Label(f"{dev['name']} ({dev['address']})")))
                        self.notify(f"Found {len(devices)} device(s)", severity="success")
                    else:
                        list_view.append(ListItem(Label("No devices found")))
                        self.notify("No devices found", severity="warning")
                
                self.call_from_thread(update_list)
            except Exception as e:
                def show_error():
                    list_view.clear()
                    list_view.append(ListItem(Label(f"Error: {e}")))
                    self.notify(f"Scan failed: {e}", severity="error")
                self.call_from_thread(show_error)
        
        import threading
        threading.Thread(target=do_scan, daemon=True).start()

    def _get_selected_address(self) -> str | None:
        """Extract MAC address from selected device string."""
        if not self._selected_bt_device:
            self.notify("Please select a device first", severity="warning")
            return None
        
        # Extract MAC from format "Name (AA:BB:CC:DD:EE:FF)"
        import re
        match = re.search(r'\(([0-9A-Fa-f:]{17})\)', self._selected_bt_device)
        if match:
            return match.group(1)
        
        self.notify("Could not extract device address", severity="error")
        return None

    def pair_bluetooth(self):
        """Pair with the selected device."""
        address = self._get_selected_address()
        if not address:
            return
        
        self.notify(f"Pairing with {address}...", severity="information")
        
        def do_pair():
            try:
                from lib import bluetooth
                success, msg = bluetooth.pair_device(address)
                
                def update_ui():
                    if success:
                        self.notify(msg, severity="success")
                        self.load_paired_devices()
                    else:
                        self.notify(msg, severity="error")
                
                self.call_from_thread(update_ui)
            except Exception as e:
                self.call_from_thread(lambda: self.notify(f"Pair failed: {e}", severity="error"))
        
        import threading
        threading.Thread(target=do_pair, daemon=True).start()

    def connect_bluetooth(self):
        """Connect to the selected paired device."""
        address = self._get_selected_address()
        if not address:
            return
        
        self.notify(f"Connecting to {address}...", severity="information")
        
        def do_connect():
            try:
                from lib import bluetooth
                success, msg = bluetooth.connect_device(address)
                
                def update_ui():
                    if success:
                        self.notify(msg, severity="success")
                    else:
                        self.notify(msg, severity="error")
                
                self.call_from_thread(update_ui)
            except Exception as e:
                self.call_from_thread(lambda: self.notify(f"Connect failed: {e}", severity="error"))
        
        import threading
        threading.Thread(target=do_connect, daemon=True).start()

    def disconnect_bluetooth(self):
        """Disconnect from the selected device."""
        address = self._get_selected_address()
        if not address:
            return
        
        self.notify(f"Disconnecting from {address}...", severity="information")
        
        def do_disconnect():
            try:
                from lib import bluetooth
                success, msg = bluetooth.disconnect_device(address)
                
                def update_ui():
                    if success:
                        self.notify(msg, severity="success")
                    else:
                        self.notify(msg, severity="error")
                
                self.call_from_thread(update_ui)
            except Exception as e:
                self.call_from_thread(lambda: self.notify(f"Disconnect failed: {e}", severity="error"))
        
        import threading
        threading.Thread(target=do_disconnect, daemon=True).start()

    def remove_bluetooth(self):
        """Remove (unpair) the selected device."""
        address = self._get_selected_address()
        if not address:
            return
        
        self.notify(f"Removing {address}...", severity="information")
        
        def do_remove():
            try:
                from lib import bluetooth
                success, msg = bluetooth.remove_device(address)
                
                def update_ui():
                    if success:
                        self.notify(msg, severity="success")
                        self.load_paired_devices()
                    else:
                        self.notify(msg, severity="error")
                
                self.call_from_thread(update_ui)
            except Exception as e:
                self.call_from_thread(lambda: self.notify(f"Remove failed: {e}", severity="error"))
        
        import threading
        threading.Thread(target=do_remove, daemon=True).start()

    # ==================== Phone Keyboard Methods ====================

    def enable_phone_kb_mode(self):
        """Enable pairing mode for phone keyboard connection."""
        self.notify("Enabling pairing mode...", severity="information")
        
        def do_enable():
            try:
                from lib import bluetooth
                success, msg = bluetooth.enable_pairing_mode()
                
                def update_ui():
                    if success:
                        self.notify(msg, severity="success")
                        try:
                            self.query_one("#phone-kb-status", Static).update(
                                "Status: 📡 DISCOVERABLE - Waiting for phone to connect..."
                            )
                        except:
                            pass
                        self.refresh_bt_status()
                    else:
                        self.notify(f"Failed: {msg}", severity="error")
                
                self.call_from_thread(update_ui)
            except Exception as e:
                self.call_from_thread(lambda: self.notify(f"Enable failed: {e}", severity="error"))
        
        import threading
        threading.Thread(target=do_enable, daemon=True).start()

    def disable_phone_kb_mode(self):
        """Disable pairing mode."""
        self.notify("Disabling pairing mode...", severity="information")
        
        def do_disable():
            try:
                from lib import bluetooth
                success, msg = bluetooth.disable_pairing_mode()
                
                def update_ui():
                    self.notify(msg, severity="success" if success else "error")
                    try:
                        self.query_one("#phone-kb-status", Static).update(
                            "Status: Not in pairing mode"
                        )
                    except:
                        pass
                    self.refresh_bt_status()
                
                self.call_from_thread(update_ui)
            except Exception as e:
                self.call_from_thread(lambda: self.notify(f"Disable failed: {e}", severity="error"))
        
        import threading
        threading.Thread(target=do_disable, daemon=True).start()

    def trust_phone_kb(self):
        """Trust the selected device for auto-reconnection."""
        address = self._get_selected_address()
        if not address:
            return
        
        self.notify(f"Trusting {address}...", severity="information")
        
        def do_trust():
            try:
                from lib import bluetooth
                success, msg = bluetooth.trust_device(address)
                
                def update_ui():
                    if success:
                        self.notify(msg, severity="success")
                    else:
                        self.notify(msg, severity="error")
                
                self.call_from_thread(update_ui)
            except Exception as e:
                self.call_from_thread(lambda: self.notify(f"Trust failed: {e}", severity="error"))
        
        import threading
        threading.Thread(target=do_trust, daemon=True).start()

    # ==================== Screenshot and Clipboard Methods ====================

    def take_screenshot(self):
        """Capture a screenshot from the framebuffer."""
        import time
        import datetime
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        screenshot_path = f"/tmp/baseline_screenshot_{timestamp}.png"
        
        self.notify("Capturing screenshot...", severity="information")
        
        def do_capture():
            try:
                # Try fbgrab first (framebuffer capture)
                result = subprocess.run(
                    ["fbgrab", screenshot_path],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                if result.returncode == 0 and os.path.exists(screenshot_path):
                    self.call_from_thread(lambda: self.notify(
                        f"📸 Screenshot saved: {screenshot_path}", 
                        severity="success"
                    ))
                    return
                
                # Fallback: try using cat /dev/fb0 + conversion
                fb_raw = f"/tmp/fb_raw_{timestamp}.raw"
                result = subprocess.run(
                    ["cat", "/dev/fb0"],
                    capture_output=True,
                    timeout=5
                )
                if result.returncode == 0:
                    with open(fb_raw, 'wb') as f:
                        f.write(result.stdout)
                    self.call_from_thread(lambda: self.notify(
                        f"📸 Raw framebuffer saved: {fb_raw}", 
                        severity="success"
                    ))
                    return
                
                # If all else fails
                self.call_from_thread(lambda: self.notify(
                    "Screenshot failed - no capture tool available", 
                    severity="error"
                ))
            except Exception as e:
                self.call_from_thread(lambda: self.notify(f"Screenshot error: {e}", severity="error"))
        
        import threading
        threading.Thread(target=do_capture, daemon=True).start()

    def paste_clipboard(self):
        """Paste text from the clipboard input field."""
        try:
            clipboard_input = self.query_one("#inp-clipboard")
            text = clipboard_input.value
            
            if not text:
                self.notify("No text in clipboard input", severity="warning")
                return
            
            # Save to a temp file that can be read by other apps
            clipboard_file = "/tmp/baseline_clipboard.txt"
            with open(clipboard_file, 'w') as f:
                f.write(text)
            
            self.notify(f"📋 Clipboard saved ({len(text)} chars): {clipboard_file}", severity="success")
            
            # Also try to set system clipboard if xclip is available
            try:
                proc = subprocess.Popen(
                    ["xclip", "-selection", "clipboard"],
                    stdin=subprocess.PIPE,
                    text=True
                )
                proc.communicate(input=text)
            except FileNotFoundError:
                pass  # xclip not available, that's fine
            
            # Clear the input after paste
            clipboard_input.value = ""
            
        except Exception as e:
            self.notify(f"Clipboard error: {e}", severity="error")
