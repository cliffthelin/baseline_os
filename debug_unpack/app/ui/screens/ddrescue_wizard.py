"""
Disk Rescue Wizard Screen - Interactive UI for GNU ddrescue data recovery.
"""
from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Input, Log, ProgressBar, Static
from textual.containers import Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from textual.binding import Binding
from lib.storage import get_partitions
import os
import subprocess
import threading


def get_physical_disks():
    """Get list of physical disks (not partitions)."""
    disks = []
    try:
        result = subprocess.run(
            ["lsblk", "-J", "-d", "-o", "NAME,SIZE,MODEL,TRAN"],
            capture_output=True, text=True
        )
        import json
        data = json.loads(result.stdout)
        for dev in data.get('blockdevices', []):
            disks.append({
                'name': dev.get('name'),
                'path': f"/dev/{dev.get('name')}",
                'size': dev.get('size', 'Unknown'),
                'model': dev.get('model', 'Unknown'),
                'transport': dev.get('tran', 'Unknown')
            })
    except:
        pass
    return disks


class DdrescueWizard(Vertical):
    """
    Interactive wizard for data recovery using GNU ddrescue.
    Embedded Widget version.
    """
    
    CSS = """
    DdrescueWizard {
        background: $background;
        height: 1fr;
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
    
    .warning-box {
        background: rgba(255, 0, 0, 0.1);
        border: solid $error;
        padding: 1;
        margin-bottom: 1;
    }
    
    .info-box {
        background: rgba(0, 100, 255, 0.1);
        border: solid $primary;
        padding: 1;
        margin-bottom: 1;
    }
    
    #log-view {
        height: 1fr;
        min-height: 12;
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
    
    Input {
        width: 100%;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🚑 DISK RESCUE WIZARD (ddrescue)", classes="header-title")
        
        with ScrollableContainer():
            # Warning
            with Vertical(classes="warning-box"):
                yield Label("⚠️ DATA RECOVERY MODE")
                yield Label("Use this tool to recover data from failing or damaged drives.")
                yield Label("The source drive should be read-only or minimally accessed.")
            
            # Info
            with Vertical(classes="info-box"):
                yield Label("💡 ddrescue is resumable - use the same mapfile to continue recovery.")
                yield Label("Tip: Copy to an image file first, then recover files from the image.")
            
            # Step 1: Source
            with Vertical(classes="panel-box"):
                yield Label("1. Select Source (Failing Drive/Partition)", classes="panel-title")
                yield Select([], id="sel-source", prompt="Select Source Device")
                yield Label("Choose the drive or partition you want to recover FROM", classes="size-label")

            # Step 2: Destination
            with Vertical(classes="panel-box"):
                yield Label("2. Destination Image File", classes="panel-title")
                yield Input(placeholder="/path/to/recovered.img", id="input-dest")
                yield Label("This will be a raw disk image of the source", classes="size-label")

            # Step 3: Map File
            with Vertical(classes="panel-box"):
                yield Label("3. Map File (for resume)", classes="panel-title")
                yield Input(placeholder="/path/to/rescue.map", id="input-mapfile")
                yield Label("Keep this file to resume interrupted recovery", classes="size-label")

            # Options
            with Vertical(classes="panel-box"):
                yield Label("4. Recovery Mode", classes="panel-title")
                yield Select([
                    ("Standard (recommended)", "standard"),
                    ("Fast first pass (-n)", "fast"),
                    ("Scrape mode (-r3)", "scrape"),
                    ("Direct access (-d)", "direct"),
                ], id="sel-mode", value="standard")

            # Actions
            with Horizontal(classes="action-row"):
                yield Button("▶️ START RECOVERY", id="btn-start", variant="success", disabled=True)
                yield Button("⏹️ STOP", id="btn-stop", variant="error", disabled=True)

            yield Label("Recovery Log:", classes="label")
            yield Log(id="log-view", highlight=True)


    def on_mount(self):
        self.refresh_sources()
        self.recovery_process = None

    def refresh_sources(self):
        # Get both disks and partitions
        disks = get_physical_disks()
        parts = get_partitions()
        
        opts = []
        
        # Add disks first
        for d in disks:
            label = f"💾 {d['name']} ({d['size']}) - {d['model']}"
            opts.append((label, d['path']))
        
        # Add partitions
        for p in parts:
            label = f"   └─ {p['name']} ({p['size']}) - {p.get('fs', 'unknown')}"
            opts.append((label, p['path']))
        
        if os.environ.get("BASELINE_MOCK"):
            opts.append(("Mock Failing Disk (500G)", "/dev/mock_failing"))
        
        self.query_one("#sel-source", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.select.id == "sel-source" and event.value != Select.BLANK:
            # Auto-suggest filenames based on source
            source_name = os.path.basename(event.value)
            self.query_one("#input-dest").value = f"/tmp/{source_name}_recovered.img"
            self.query_one("#input-mapfile").value = f"/tmp/{source_name}_rescue.map"
            self.check_ready()

    def on_input_changed(self, event: Input.Changed):
        self.check_ready()

    def check_ready(self):
        source = self.query_one("#sel-source", Select).value
        dest = self.query_one("#input-dest", Input).value.strip()
        mapfile = self.query_one("#input-mapfile", Input).value.strip()
        
        is_ready = source != Select.BLANK and len(dest) > 0 and len(mapfile) > 0
        self.query_one("#btn-start").disabled = not is_ready

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        
        if btn == "btn-back":
            if self.recovery_process:
                self.notify("Stop recovery first!", severity="warning")
                return
            self.app.action_nav_imaging()
        elif btn == "btn-start":
            self.start_recovery()
        elif btn == "btn-stop":
            self.stop_recovery()

    def start_recovery(self):
        source = self.query_one("#sel-source", Select).value
        dest = self.query_one("#input-dest", Input).value.strip()
        mapfile = self.query_one("#input-mapfile", Input).value.strip()
        mode = self.query_one("#sel-mode", Select).value
        
        self.append_log("=" * 50)
        self.append_log(f"Starting ddrescue recovery...")
        self.append_log(f"Source: {source}")
        self.append_log(f"Destination: {dest}")
        self.append_log(f"Map file: {mapfile}")
        self.append_log(f"Mode: {mode}")
        self.append_log("=" * 50)
        
        # Build command
        cmd = ["ddrescue"]
        
        if mode == "fast":
            cmd.append("-n")  # No-scrape mode (first pass)
        elif mode == "scrape":
            cmd.extend(["-r", "3"])  # Retry 3 times
        elif mode == "direct":
            cmd.append("-d")  # Direct disk access
        
        cmd.extend([source, dest, mapfile])
        
        self.append_log(f"Command: {' '.join(cmd)}")
        
        self.query_one("#btn-start").disabled = True
        self.query_one("#btn-stop").disabled = False
        
        if os.environ.get("BASELINE_MOCK"):
            self.append_log("Mock: Rescue in progress...")
            self.append_log("Mock: rescued: 100 MB,  errsize: 512 B,  current rate: 50 MB/s")
            self.append_log("Mock: ipos: 100 MB,  opos: 100 MB")
            self.append_log("Mock: Recovery complete!")
            self.query_one("#btn-start").disabled = False
            self.query_one("#btn-stop").disabled = True
            self.notify("Mock recovery completed!", severity="success")
            return
        
        threading.Thread(target=self._run_ddrescue, args=(cmd,), daemon=True).start()

    def _run_ddrescue(self, cmd):
        try:
            self.recovery_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True
            )
            
            while True:
                line = self.recovery_process.stdout.readline()
                if not line and self.recovery_process.poll() is not None:
                    break
                if line:
                    self.app.call_from_thread(self.append_log, line.strip())
            
            rc = self.recovery_process.returncode
            if rc == 0:
                self.app.call_from_thread(self.notify, "Recovery completed successfully!", severity="success")
            else:
                self.app.call_from_thread(self.notify, f"Recovery ended with code {rc}", severity="warning")
                
        except Exception as e:
            self.app.call_from_thread(self.append_log, f"Error: {str(e)}")
            self.app.call_from_thread(self.notify, f"Recovery failed: {e}", severity="error")
        
        finally:
            self.recovery_process = None
            self.app.call_from_thread(self._finish_recovery)

    def _finish_recovery(self):
        self.query_one("#btn-start").disabled = False
        self.query_one("#btn-stop").disabled = True

    def stop_recovery(self):
        if self.recovery_process:
            self.append_log("Stopping recovery (graceful)...")
            self.recovery_process.terminate()
            self.notify("Recovery stopped. Use the same mapfile to resume.", severity="warning")
