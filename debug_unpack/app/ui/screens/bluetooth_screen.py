"""
Bluetooth Management Screen - Full device management interface.
"""
from textual.app import ComposeResult
from textual.widgets import Label, Button, DataTable, Static, Log, TabbedContent, TabPane, Input
from textual.containers import Container, Vertical, Horizontal, VerticalScroll
from textual.screen import Screen
from textual.binding import Binding
import threading
import os

from lib import bluetooth as bt


class BluetoothScreen(Screen):
    """
    Comprehensive Bluetooth management with device discovery, pairing,
    file transfer, audio routing, and phone keyboard support.
    """
    BINDINGS = [
        Binding("escape", "back", "Back"),
        Binding("s", "scan", "Scan"),
        Binding("r", "refresh", "Refresh"),
    ]

    CSS = """
    BluetoothScreen {
        background: $background;
    }
    
    .header {
        text-align: center;
        background: #0066ff;
        color: white;
        text-style: bold;
        padding: 1;
    }
    
    .status-bar {
        background: $surface;
        padding: 1;
        border-bottom: solid $primary-background;
    }
    
    .section-title {
        color: $primary;
        text-style: bold;
        padding-left: 1;
        margin-top: 1;
    }
    
    #nearby-table, #paired-table {
        height: 8;
        border: solid $secondary;
        margin: 0 1;
    }
    
    .action-bar {
        height: auto;
        padding: 1;
    }
    
    .action-btn {
        margin-right: 1;
    }
    
    #log-panel {
        height: 1fr;
        min-height: 6;
        border: solid $primary-background;
        margin: 1;
    }
    
    .info-panel {
        background: $surface;
        padding: 1;
        margin: 1;
        border: solid $primary-background;
    }
    
    .caps-label {
        color: $success;
    }
    
    #file-input {
        margin: 1;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🔵 BLUETOOTH MANAGEMENT", classes="header")
        yield Static("Loading...", id="bt-status-bar", classes="status-bar")
        
        with TabbedContent():
            # Devices Tab
            with TabPane("📱 Devices", id="tab-devices"):
                yield Label("🔍 Nearby Devices", classes="section-title")
                yield DataTable(id="nearby-table", cursor_type="row")
                
                yield Label("🔗 Paired Devices", classes="section-title")
                yield DataTable(id="paired-table", cursor_type="row")
                
                with Horizontal(classes="action-bar"):
                    yield Button("🔄 Scan", id="btn-scan", variant="primary", classes="action-btn")
                    yield Button("🔗 Pair", id="btn-pair", variant="success", classes="action-btn")
                    yield Button("▶ Connect", id="btn-connect", variant="primary", classes="action-btn")
                    yield Button("⏸ Disconnect", id="btn-disconnect", classes="action-btn")
                    yield Button("✅ Trust", id="btn-trust", classes="action-btn")
                    yield Button("🗑 Remove", id="btn-remove", variant="error", classes="action-btn")
                
                yield Static("", id="device-info-panel", classes="info-panel")
            
            # File Transfer Tab
            with TabPane("📁 File Transfer", id="tab-files"):
                yield Static("""📁 BLUETOOTH FILE TRANSFER

Send files to paired Bluetooth devices using OBEX Object Push.

HOW TO USE:
1. Pair and connect a device in the Devices tab
2. Enter the file path below (or use the file picker)
3. Click "Send File"

Note: The receiving device must accept the file transfer.
""", classes="info-panel")
                
                yield Label("File to send:", classes="section-title")
                yield Input(placeholder="/path/to/file.jpg", id="file-input")
                
                with Horizontal(classes="action-bar"):
                    yield Button("📤 Send File", id="btn-send-file", variant="success", classes="action-btn")
                    yield Button("📸 Send Screenshot", id="btn-send-screenshot", variant="warning", classes="action-btn")
                
                yield Log(id="transfer-log", highlight=True)
            
            # Audio Tab
            with TabPane("🎧 Audio", id="tab-audio"):
                yield Static("""🎧 BLUETOOTH AUDIO

Connect to Bluetooth speakers and headphones.

This tab allows you to:
• Connect to A2DP audio devices
• Route system audio to Bluetooth
• Manage audio sinks
""", classes="info-panel")
                
                yield Label("🔊 Available Audio Devices", classes="section-title")
                yield DataTable(id="audio-table", cursor_type="row")
                
                with Horizontal(classes="action-bar"):
                    yield Button("🔄 Refresh Audio", id="btn-refresh-audio", variant="primary", classes="action-btn")
                    yield Button("🔊 Set as Output", id="btn-set-audio", variant="success", classes="action-btn")
                    yield Button("▶ Connect Audio", id="btn-connect-audio", classes="action-btn")
            
            # Phone Keyboard Tab
            with TabPane("📱 Phone KB", id="tab-phone"):
                yield Static("""📱 PHONE KEYBOARD MODE

Use your smartphone as a wireless keyboard for Baseline OS.

SETUP:
1. Install a Bluetooth keyboard app on your phone:
   • Android: "Serverless Bluetooth Keyboard" 
   • iPhone: "Bluetooth Keyboard Pro"

2. Click "Enable Pairing Mode" below

3. In your phone's BT keyboard app, search and connect

4. Start typing on your phone!
""", classes="info-panel")
                
                yield Static("Status: Not in pairing mode", id="phone-kb-status", classes="status-bar")
                
                with Horizontal(classes="action-bar"):
                    yield Button("📡 Enable Pairing", id="btn-enable-pair", variant="success", classes="action-btn")
                    yield Button("🔒 Disable Pairing", id="btn-disable-pair", classes="action-btn")
        
        # Log at bottom
        yield Label("📜 Activity Log", classes="section-title")
        yield Log(id="log-panel", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Close", id="btn-close", variant="error")

    def on_mount(self):
        self.selected_device = None
        self.nearby_devices = []
        self.paired_devices = []
        
        # Setup tables
        nearby = self.query_one("#nearby-table", DataTable)
        nearby.add_columns("", "Name", "Address", "Signal")
        
        paired = self.query_one("#paired-table", DataTable)
        paired.add_columns("", "Name", "Address", "Status", "Caps")
        
        audio = self.query_one("#audio-table", DataTable)
        audio.add_columns("Name", "Address", "Status")
        
        # Initial load
        self.refresh_status()
        self.load_paired_devices()

    def refresh_status(self):
        """Refresh Bluetooth adapter status."""
        def do_refresh():
            status = bt.get_bluetooth_status_summary()
            self.call_from_thread(self._update_status, status)
        
        threading.Thread(target=do_refresh, daemon=True).start()

    def _update_status(self, status: dict):
        """Update status bar with adapter info."""
        if status.get("adapter_found"):
            power = "🟢 ON" if status.get("powered") else "🔴 OFF"
            disc = "📡 Discoverable" if status.get("discoverable") else ""
            text = f"Adapter: {status.get('adapter_name', 'Unknown')} | {power} {disc} | Paired: {status.get('paired_count', 0)}"
        else:
            text = "⚠️ No Bluetooth adapter found"
        
        self.query_one("#bt-status-bar", Static).update(text)

    def load_paired_devices(self):
        """Load paired devices into table."""
        def do_load():
            paired = bt.get_paired_devices()
            self.call_from_thread(self._populate_paired, paired)
        
        threading.Thread(target=do_load, daemon=True).start()

    def _populate_paired(self, devices: list):
        """Populate paired devices table."""
        self.paired_devices = devices
        table = self.query_one("#paired-table", DataTable)
        table.clear()
        
        for dev in devices:
            address = dev.get("address", "")
            name = dev.get("name", "Unknown")
            
            # Get device info
            info = bt.get_device_info(address)
            status = "🟢 Connected" if info.get("connected") else "⚪ Ready"
            
            # Get capabilities
            caps = bt.get_device_capabilities(address)
            caps_str = ""
            if caps.get("audio"): caps_str += "🎧"
            if caps.get("hid"): caps_str += "⌨️"
            if caps.get("file_transfer"): caps_str += "📁"
            if caps.get("phone"): caps_str += "📱"
            
            icon = "🔗"
            table.add_row(icon, name, address, status, caps_str or "—")

    def scan_devices(self):
        """Scan for nearby Bluetooth devices."""
        self._log("🔍 Scanning for devices...")
        self.query_one("#btn-scan", Button).disabled = True
        
        def do_scan():
            # Power on first
            bt.power_on()
            
            # Scan
            devices = bt.scan_devices(duration=5)
            self.call_from_thread(self._populate_nearby, devices)
            self.call_from_thread(self.query_one("#btn-scan", Button).__setattr__, "disabled", False)
        
        threading.Thread(target=do_scan, daemon=True).start()

    def _populate_nearby(self, devices: list):
        """Populate nearby devices table."""
        self.nearby_devices = devices
        table = self.query_one("#nearby-table", DataTable)
        table.clear()
        
        if not devices:
            self._log("No devices found nearby")
            return
        
        for dev in devices:
            address = dev.get("address", "")
            name = dev.get("name", "Unknown")
            
            # Determine icon based on name
            icon = "📱"
            name_lower = name.lower()
            if "headphone" in name_lower or "airpod" in name_lower:
                icon = "🎧"
            elif "keyboard" in name_lower:
                icon = "⌨️"
            elif "mouse" in name_lower:
                icon = "🖱️"
            elif "speaker" in name_lower:
                icon = "🔊"
            
            table.add_row(icon, name, address, "—")
        
        self._log(f"Found {len(devices)} devices")

    def _log(self, message: str):
        """Add message to log panel."""
        try:
            self.query_one("#log-panel", Log).write_line(message)
        except:
            pass

    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        """Handle device selection from tables."""
        table_id = event.data_table.id
        row_idx = event.cursor_row
        
        if table_id == "nearby-table" and row_idx < len(self.nearby_devices):
            self.selected_device = self.nearby_devices[row_idx]
            self._update_device_info()
        elif table_id == "paired-table" and row_idx < len(self.paired_devices):
            self.selected_device = self.paired_devices[row_idx]
            self._update_device_info()

    def _update_device_info(self):
        """Update device info panel with selected device details."""
        if not self.selected_device:
            return
        
        address = self.selected_device.get("address", "")
        name = self.selected_device.get("name", "Unknown")
        
        info = bt.get_device_info(address)
        caps = bt.get_device_capabilities(address)
        
        lines = [
            f"📱 {name}",
            f"   Address: {address}",
            f"   Paired: {'✅' if info.get('paired') else '❌'}",
            f"   Connected: {'✅' if info.get('connected') else '❌'}",
            f"   Trusted: {'✅' if info.get('trusted') else '❌'}",
            "",
            "Capabilities:"
        ]
        
        if caps.get("audio"): lines.append("   🎧 Audio (A2DP)")
        if caps.get("hid"): lines.append("   ⌨️ HID (Keyboard/Mouse)")
        if caps.get("file_transfer"): lines.append("   📁 File Transfer (OBEX)")
        if caps.get("phone"): lines.append("   📱 Phone Profile")
        
        if not any(caps.values()):
            lines.append("   (No known capabilities)")
        
        self.query_one("#device-info-panel", Static).update("\n".join(lines))

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        
        if btn == "btn-close":
            self.action_back()
        elif btn == "btn-scan":
            self.scan_devices()
        elif btn == "btn-pair":
            self._pair_selected()
        elif btn == "btn-connect":
            self._connect_selected()
        elif btn == "btn-disconnect":
            self._disconnect_selected()
        elif btn == "btn-trust":
            self._trust_selected()
        elif btn == "btn-remove":
            self._remove_selected()
        elif btn == "btn-send-file":
            self._send_file()
        elif btn == "btn-send-screenshot":
            self._send_screenshot()
        elif btn == "btn-refresh-audio":
            self._refresh_audio()
        elif btn == "btn-set-audio":
            self._set_audio_output()
        elif btn == "btn-connect-audio":
            self._connect_audio()
        elif btn == "btn-enable-pair":
            self._enable_pairing()
        elif btn == "btn-disable-pair":
            self._disable_pairing()

    def _pair_selected(self):
        """Pair with selected device."""
        if not self.selected_device:
            self.notify("Select a device first", severity="warning")
            return
        
        address = self.selected_device.get("address")
        name = self.selected_device.get("name", "Unknown")
        self._log(f"🔗 Pairing with {name}...")
        
        def do_pair():
            success, msg = bt.pair_and_trust_device(address)
            self.call_from_thread(self._log, f"   {msg}")
            if success:
                self.call_from_thread(self.notify, f"Paired with {name}", severity="success")
                self.call_from_thread(self.load_paired_devices)
            else:
                self.call_from_thread(self.notify, f"Pairing failed: {msg}", severity="error")
        
        threading.Thread(target=do_pair, daemon=True).start()

    def _connect_selected(self):
        """Connect to selected device."""
        if not self.selected_device:
            self.notify("Select a device first", severity="warning")
            return
        
        address = self.selected_device.get("address")
        name = self.selected_device.get("name", "Unknown")
        self._log(f"▶ Connecting to {name}...")
        
        def do_connect():
            success, msg = bt.connect_device(address)
            self.call_from_thread(self._log, f"   {msg}")
            if success:
                self.call_from_thread(self.notify, f"Connected to {name}", severity="success")
                self.call_from_thread(self.load_paired_devices)
            else:
                self.call_from_thread(self.notify, f"Connection failed", severity="error")
        
        threading.Thread(target=do_connect, daemon=True).start()

    def _disconnect_selected(self):
        """Disconnect from selected device."""
        if not self.selected_device:
            return
        
        address = self.selected_device.get("address")
        name = self.selected_device.get("name", "Unknown")
        self._log(f"⏸ Disconnecting from {name}...")
        
        def do_disconnect():
            success, msg = bt.disconnect_device(address)
            self.call_from_thread(self._log, f"   {msg}")
            self.call_from_thread(self.load_paired_devices)
        
        threading.Thread(target=do_disconnect, daemon=True).start()

    def _trust_selected(self):
        """Trust selected device."""
        if not self.selected_device:
            return
        
        address = self.selected_device.get("address")
        self._log(f"✅ Trusting {address}...")
        
        def do_trust():
            success, msg = bt.trust_device(address)
            self.call_from_thread(self._log, f"   {msg}")
        
        threading.Thread(target=do_trust, daemon=True).start()

    def _remove_selected(self):
        """Remove selected paired device."""
        if not self.selected_device:
            return
        
        address = self.selected_device.get("address")
        name = self.selected_device.get("name", "Unknown")
        self._log(f"🗑 Removing {name}...")
        
        def do_remove():
            success, msg = bt.remove_device(address)
            self.call_from_thread(self._log, f"   {msg}")
            if success:
                self.call_from_thread(self.load_paired_devices)
        
        threading.Thread(target=do_remove, daemon=True).start()

    def _send_file(self):
        """Send file to selected device."""
        if not self.selected_device:
            self.notify("Select a device first", severity="warning")
            return
        
        filepath = self.query_one("#file-input", Input).value
        if not filepath:
            self.notify("Enter a file path", severity="warning")
            return
        
        address = self.selected_device.get("address")
        name = self.selected_device.get("name", "Unknown")
        
        log = self.query_one("#transfer-log", Log)
        log.write_line(f"📤 Sending {filepath} to {name}...")
        
        def do_send():
            success, msg = bt.send_file(address, filepath)
            self.call_from_thread(log.write_line, f"   {msg}")
            if success:
                self.call_from_thread(self.notify, "File sent!", severity="success")
            else:
                self.call_from_thread(self.notify, "Transfer failed", severity="error")
        
        threading.Thread(target=do_send, daemon=True).start()

    def _send_screenshot(self):
        """Capture and send screenshot to selected device."""
        if not self.selected_device:
            self.notify("Select a device first", severity="warning")
            return
        
        address = self.selected_device.get("address")
        name = self.selected_device.get("name", "Unknown")
        
        log = self.query_one("#transfer-log", Log)
        log.write_line(f"📸 Capturing and sending screenshot to {name}...")
        
        def do_send():
            success, msg = bt.send_screenshot(address)
            self.call_from_thread(log.write_line, f"   {msg}")
            if success:
                self.call_from_thread(self.notify, "Screenshot sent!", severity="success")
            else:
                self.call_from_thread(self.notify, "Failed", severity="error")
        
        threading.Thread(target=do_send, daemon=True).start()

    def _refresh_audio(self):
        """Refresh audio devices list."""
        table = self.query_one("#audio-table", DataTable)
        table.clear()
        
        # Get audio-capable paired devices
        for dev in self.paired_devices:
            address = dev.get("address", "")
            name = dev.get("name", "Unknown")
            
            if bt.supports_audio(address):
                info = bt.get_device_info(address)
                status = "🟢 Connected" if info.get("connected") else "⚪ Ready"
                table.add_row(name, address, status)

    def _set_audio_output(self):
        """Set selected audio device as output."""
        # Get available sinks
        sinks = bt.list_audio_sinks()
        if sinks:
            success, msg = bt.set_audio_sink(sinks[0]["name"])
            self._log(msg)
            self.notify(msg, severity="success" if success else "error")
        else:
            self.notify("No Bluetooth audio sinks available", severity="warning")

    def _connect_audio(self):
        """Connect to audio device."""
        if not self.selected_device:
            self.notify("Select a device first", severity="warning")
            return
        
        address = self.selected_device.get("address")
        self._log(f"🎧 Connecting audio to {address}...")
        
        def do_connect():
            success, msg = bt.connect_audio_device(address)
            self.call_from_thread(self._log, msg)
            self.call_from_thread(self._refresh_audio)
        
        threading.Thread(target=do_connect, daemon=True).start()

    def _enable_pairing(self):
        """Enable phone keyboard pairing mode."""
        self._log("📡 Enabling pairing mode...")
        
        def do_enable():
            success, msg = bt.enable_pairing_mode()
            self.call_from_thread(self._log, msg)
            if success:
                self.call_from_thread(
                    self.query_one("#phone-kb-status", Static).update,
                    "Status: 📡 DISCOVERABLE - Ready for phone keyboard pairing"
                )
        
        threading.Thread(target=do_enable, daemon=True).start()

    def _disable_pairing(self):
        """Disable pairing mode."""
        success, msg = bt.disable_pairing_mode()
        self._log(msg)
        self.query_one("#phone-kb-status", Static).update("Status: Not in pairing mode")

    def action_back(self):
        self.app.pop_screen()

    def action_scan(self):
        self.scan_devices()

    def action_refresh(self):
        self.refresh_status()
        self.load_paired_devices()
