"""
Clone Disk Wizard Screen - Interactive UI for disk-to-disk cloning.
"""
from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Input, Log, ProgressBar, Static
from textual.containers import Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from textual.binding import Binding
import os
import subprocess
import threading
import json


def get_physical_disks():
    """Get list of physical disks (not partitions)."""
    disks = []
    try:
        result = subprocess.run(
            ["lsblk", "-J", "-d", "-o", "NAME,SIZE,MODEL,TRAN,RO"],
            capture_output=True, text=True
        )
        data = json.loads(result.stdout)
        for dev in data.get('blockdevices', []):
            disks.append({
                'name': dev.get('name'),
                'path': f"/dev/{dev.get('name')}",
                'size': dev.get('size', 'Unknown'),
                'size_bytes': parse_size(dev.get('size', '0')),
                'model': dev.get('model', 'Unknown'),
                'transport': dev.get('tran', 'Unknown'),
                'readonly': dev.get('ro', False)
            })
    except:
        pass
    return disks


def parse_size(size_str):
    """Parse size string like '500G' into bytes."""
    if not size_str:
        return 0
    try:
        size_str = size_str.upper().strip()
        multipliers = {'K': 1024, 'M': 1024**2, 'G': 1024**3, 'T': 1024**4}
        for suffix, mult in multipliers.items():
            if size_str.endswith(suffix):
                return int(float(size_str[:-1]) * mult)
        return int(size_str)
    except:
        return 0


class CloneWizard(Vertical):
    """
    Interactive wizard for disk-to-disk cloning using dd.
    Embedded Widget version.
    """
    
    CSS = """
    CloneWizard {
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
    
    .danger-box {
        background: rgba(255, 0, 0, 0.15);
        border: double $error;
        padding: 1;
        margin-bottom: 1;
    }
    
    .warning-text {
        color: $error;
        text-style: bold;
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
    
    .size-comparison {
        padding: 1;
        background: $surface-lighten-1;
        margin: 1 0;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🐑 CLONE DISK WIZARD", classes="header-title")
        
        with ScrollableContainer():
            # Danger Warning
            with Vertical(classes="danger-box"):
                yield Label("⚠️ DESTRUCTIVE OPERATION", classes="warning-text")
                yield Label("Cloning will COMPLETELY OVERWRITE the target disk.")
                yield Label("ALL DATA on the target will be PERMANENTLY LOST.")
                yield Label("Make absolutely sure you select the correct disks!")
            
            # Step 1: Source Disk
            with Vertical(classes="panel-box"):
                yield Label("1. Select Source Disk (to clone FROM)", classes="panel-title")
                yield Select([], id="sel-source", prompt="Select Source Disk")

            # Step 2: Target Disk
            with Vertical(classes="panel-box"):
                yield Label("2. Select Target Disk (to clone TO)", classes="panel-title")
                yield Select([], id="sel-target", prompt="Select Target Disk")
                yield Label("Target disk will be completely overwritten!", classes="warning-text")

            # Size Comparison
            with Vertical(classes="size-comparison", id="size-panel"):
                yield Label("📊 Size Comparison:", classes="panel-title")
                yield Label("Source: Not selected", id="lbl-source-size")
                yield Label("Target: Not selected", id="lbl-target-size")
                yield Label("", id="lbl-size-warning")

            # Confirmation
            with Vertical(classes="panel-box"):
                yield Label("3. Confirmation", classes="panel-title")
                yield Label("Type 'CLONE' to unlock the clone button:", classes="label")
                with Horizontal():
                    yield Input(placeholder="CLONE", id="input-confirm")

            # Progress
            with Vertical(classes="panel-box"):
                yield Label("4. Progress", classes="panel-title")
                yield ProgressBar(total=100, show_eta=True, id="progress-bar")
                yield Label("Ready", id="lbl-status")

            # Actions
            with Horizontal(classes="action-row"):
                yield Button("🐑 START CLONE", id="btn-start", variant="error", disabled=True)
                yield Button("⏹️ STOP", id="btn-stop", variant="warning", disabled=True)

            yield Label("Clone Log:", classes="label")
            yield Log(id="log-view", highlight=True)
        
        # Back button handled by Tab container usually, but keeping action bar for now
        # Removed Back button as it's embedded in a Tab now


    def on_mount(self):
        self.refresh_disks()
        self.clone_process = None
        self.source_size = 0
        self.target_size = 0

    def refresh_disks(self):
        disks = get_physical_disks()
        
        opts = []
        for d in disks:
            label = f"{d['name']} ({d['size']}) - {d['model']}"
            opts.append((label, d['path']))
        
        if os.environ.get("BASELINE_MOCK"):
            opts.append(("Mock Source Disk (500G)", "/dev/mock_source"))
            opts.append(("Mock Target Disk (1T)", "/dev/mock_target"))
        
        self.query_one("#sel-source", Select).set_options(opts)
        self.query_one("#sel-target", Select).set_options(opts)
        self.disks = {d['path']: d for d in disks}

    def on_select_changed(self, event: Select.Changed):
        source = self.query_one("#sel-source", Select).value
        target = self.query_one("#sel-target", Select).value
        
        # Update size display
        if source != Select.BLANK and source in self.disks:
            d = self.disks[source]
            self.source_size = d['size_bytes']
            self.query_one("#lbl-source-size").update(f"Source: {d['size']} ({d['model']})")
        elif source == "/dev/mock_source":
            self.source_size = 500 * 1024**3
            self.query_one("#lbl-source-size").update("Source: 500G (Mock)")
        
        if target != Select.BLANK and target in self.disks:
            d = self.disks[target]
            self.target_size = d['size_bytes']
            self.query_one("#lbl-target-size").update(f"Target: {d['size']} ({d['model']})")
        elif target == "/dev/mock_target":
            self.target_size = 1024 * 1024**3
            self.query_one("#lbl-target-size").update("Target: 1T (Mock)")
        
        # Size warning
        warning_lbl = self.query_one("#lbl-size-warning")
        if self.source_size > 0 and self.target_size > 0:
            if self.target_size < self.source_size:
                warning_lbl.update("⚠️ WARNING: Target is SMALLER than source! Data will be truncated!")
                warning_lbl.add_class("warning-text")
            elif self.target_size > self.source_size:
                warning_lbl.update("✅ Target is larger than source - OK")
                warning_lbl.remove_class("warning-text")
            else:
                warning_lbl.update("✅ Disks are the same size - OK")
                warning_lbl.remove_class("warning-text")
        
        # Check if same disk selected
        if source != Select.BLANK and target != Select.BLANK and source == target:
            warning_lbl.update("❌ ERROR: Source and target are the same disk!")
            warning_lbl.add_class("warning-text")
        
        self.check_ready()

    def on_input_changed(self, event: Input.Changed):
        if event.input.id == "input-confirm":
            self.check_ready()

    def check_ready(self):
        source = self.query_one("#sel-source", Select).value
        target = self.query_one("#sel-target", Select).value
        confirm = self.query_one("#input-confirm", Input).value.strip().upper()
        
        is_ready = (
            source != Select.BLANK and 
            target != Select.BLANK and 
            source != target and
            confirm == "CLONE"
        )
        self.query_one("#btn-start").disabled = not is_ready

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        
        if btn == "btn-back":
            if self.clone_process:
                self.notify("Stop cloning first!", severity="warning")
                return
            self.app.action_nav_imaging()
        elif btn == "btn-start":
            self.start_clone()
        elif btn == "btn-stop":
            self.stop_clone()

    def start_clone(self):
        source = self.query_one("#sel-source", Select).value
        target = self.query_one("#sel-target", Select).value
        
        self.append_log("=" * 50)
        self.append_log("⚠️ STARTING DISK CLONE - THIS IS DESTRUCTIVE!")
        self.append_log(f"Source: {source}")
        self.append_log(f"Target: {target}")
        self.append_log("=" * 50)
        
        cmd = ["dd", f"if={source}", f"of={target}", "bs=4M", "status=progress", "conv=sync,noerror"]
        self.append_log(f"Command: {' '.join(cmd)}")
        
        self.query_one("#btn-start").disabled = True
        self.query_one("#btn-stop").disabled = False
        self.query_one("#lbl-status").update("Cloning in progress...")
        
        if os.environ.get("BASELINE_MOCK"):
            self.append_log("Mock: Cloning in progress...")
            self.append_log("Mock: 100 MB copied, 50 MB/s")
            self.append_log("Mock: 500 GB copied, 50 MB/s")
            self.append_log("Mock: Clone complete!")
            self.query_one("#btn-start").disabled = False
            self.query_one("#btn-stop").disabled = True
            self.query_one("#lbl-status").update("Complete (Mock)")
            self.notify("Mock clone completed!", severity="success")
            return
        
        threading.Thread(target=self._run_clone, args=(cmd,), daemon=True).start()

    def _run_clone(self, cmd):
        try:
            self.clone_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True
            )
            
            while True:
                line = self.clone_process.stdout.readline()
                if not line and self.clone_process.poll() is not None:
                    break
                if line:
                    self.app.call_from_thread(self.append_log, line.strip())
                    # Parse progress from dd output if possible
                    if "bytes" in line.lower():
                        self.app.call_from_thread(self._update_status, line.strip())
            
            rc = self.clone_process.returncode
            if rc == 0:
                self.app.call_from_thread(self.notify, "Clone completed successfully!", severity="success")
                self.app.call_from_thread(self._update_status, "Clone complete!")
            else:
                self.app.call_from_thread(self.notify, f"Clone ended with code {rc}", severity="warning")
                
        except Exception as e:
            self.app.call_from_thread(self.append_log, f"Error: {str(e)}")
            self.app.call_from_thread(self.notify, f"Clone failed: {e}", severity="error")
        
        finally:
            self.clone_process = None
            self.app.call_from_thread(self._finish_clone)

    def _update_status(self, status):
        self.query_one("#lbl-status").update(status[:60])

    def _finish_clone(self):
        self.query_one("#btn-start").disabled = False
        self.query_one("#btn-stop").disabled = True
        # Clear confirmation for safety
        self.query_one("#input-confirm").value = ""

    def stop_clone(self):
        if self.clone_process:
            self.append_log("⚠️ Stopping clone operation...")
            self.clone_process.terminate()
            self.notify("Clone stopped! Target disk may be in inconsistent state.", severity="error")
