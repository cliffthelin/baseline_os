from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Static, Log, Input
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from lib.wipe import get_physical_disks, run_nwipe_autonuke
import os
import subprocess

class NwipeToolsScreen(Vertical):
    """
    Interface for secure data erasure using nwipe.
    """

    CSS = """
    NwipeToolsScreen {
        background: $background;
    }
    
    .panel-box {
        padding: 1;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface;
    }
    
    .panel-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    .wipe-warning {
        color: $error;
        text-style: bold;
        background: rgba(255, 0, 0, 0.1);
        padding: 1;
        border: solid $error;
        margin-bottom: 1;
    }
    
    #log-view {
        height: 1fr;
        min-height: 10;
        border: solid $primary-background;
        background: $background;
        overflow-y: scroll;
    }
    
    .action-row {
        height: 3;
        margin-top: 1;
    }
    
    Button {
        margin-right: 1;
    }
    
    #input-confirm {
        width: 30;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🛡️ SECURE DATA ERASE (nwipe)", classes="header-title")
        
        with ScrollableContainer():
            yield Label(
                "⚠️ CAUTION: Secure wiping is IRREVERSIBLE. All data on the selected disk will be PERMANENTLY DELETED.",
                classes="wipe-warning"
            )

            # Disk Selection
            with Vertical(classes="panel-box"):
                yield Label("1. Select Target Physical Disk", classes="panel-title")
                yield Select([], id="sel-disk", prompt="Select Disk")
                yield Label("Note: Wiping partitions specifically is not supported by nwipe; it targets entire disks.", classes="text-muted")

            # Method Selection
            with Vertical(classes="panel-box"):
                yield Label("2. Select Wipe Method", classes="panel-title")
                yield Select([
                    ("Zero Fill (1 pass)", "zero"),
                    ("One Fill (1 pass)", "one"),
                    ("Random (1 pass)", "random"),
                    ("DoD 5220.22-M (3 passes)", "dod"),
                    ("DoD Short (3 passes)", "dodshort"),
                    ("Gutmann (35 passes - slow!)", "gutmann")
                ], id="sel-method", value="zero")

            # Confirmation
            with Vertical(classes="panel-box"):
                yield Label("3. Confirmation", classes="panel-title")
                with Horizontal(classes="action-row"):
                    yield Label("Type 'WIPE' to unlock: ", classes="label")
                    yield Input(placeholder="WIPE", id="input-confirm")
            
            # Action Row
            with Horizontal(classes="action-row"):
                yield Button("Launch Interactive nwipe", id="btn-interactive", variant="primary")
                yield Button("START SECURE WIPE", id="btn-start-wipe", variant="error", disabled=True)

            yield Label("Operation Log:", classes="label")
            yield Log(id="log-view", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_disks()

    def refresh_disks(self):
        disks = get_physical_disks()
        opts = []
        for d in disks:
            label = f"{d['name']} ({d['size']}) - {d['model']}"
            opts.append((label, d['path']))
        
        self.query_one("#sel-disk", Select).set_options(opts)

    def on_input_changed(self, event: Input.Changed):
        if event.input.id == "input-confirm":
            is_confirmed = event.value.upper() == "WIPE"
            self.query_one("#btn-start-wipe").disabled = not is_confirmed

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        disk = self.query_one("#sel-disk", Select).value
        method = self.query_one("#sel-method", Select).value
        
        if btn == "btn-back":
            self.app.action_nav_imaging()
            return
            
        if btn == "btn-interactive":
            self.run_interactive()
            return

        if not disk:
            self.notify("Please select a disk first.", severity="error")
            return
            
        if btn == "btn-start-wipe":
            self.run_autonuke(disk, method)

    def run_interactive(self):
        # We need to drop out of textual to run the ncurses nwipe
        self.app.run_native_tool(["sudo", "nwipe"])
        self.notify("Interactive nwipe session finished.")

    def run_autonuke(self, disk, method):
        self.append_log(f"--- STARTING SECURE WIPE ---")
        self.append_log(f"Target: {disk}")
        self.append_log(f"Method: {method}")
        
        cmd = ["sudo"] + run_nwipe_autonuke(disk, method)
        self.append_log(f"Command: {' '.join(cmd)}")
        
        if os.environ.get("BASELINE_MOCK"):
             self.append_log("Mock: Initializing nwipe...")
             self.append_log(f"Mock: Wiping {disk} with {method} method...")
             self.append_log("Mock: 10%... 30%... 60%... 90%...")
             self.append_log("Mock: Wipe successful. Verification passed.")
             self.notify("Secure Wipe Completed (Mock)", severity="success")
             return

        try:
             # Run and stream output
             process = subprocess.Popen(
                 cmd,
                 stdout=subprocess.PIPE,
                 stderr=subprocess.STDOUT,
                 text=True
             )
             
             # Note: nwipe output might be tricky to parse if it's too curses-heavy 
             # even with autonuke, but usually it logs well to stdout.
             while True:
                 line = process.stdout.readline()
                 if not line and process.poll() is not None:
                     break
                 if line:
                     self.append_log(line.strip())
                     
             if process.returncode == 0:
                 self.notify("Secure Wipe Completed Successfully", severity="success")
             else:
                 self.notify(f"Wipe Failed (Code {process.returncode})", severity="error")
                 
        except Exception as e:
             self.append_log(f"Execution Error: {e}")
             self.notify("Error executing nwipe", severity="error")
