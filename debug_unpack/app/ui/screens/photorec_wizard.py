from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Static, Log, Input, ContentSwitcher, SelectionList
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from lib.storage import get_disks, get_partitions
import os
import subprocess

class PhotoRecWizard(Vertical):
    """
    Step-by-step wizard for PhotoRec file carving.
    """

    CSS = """
    PhotoRecWizard {
        background: $background;
    }
    
    .wizard-step {
        padding: 2;
        border: solid $primary;
        background: $surface;
        margin: 2;
        height: auto;
    }
    
    .step-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    .step-desc {
        margin-bottom: 2;
        color: $text-muted;
    }
    
    .action-row {
        height: 3;
        margin-top: 2;
    }
    
    Button {
        margin-right: 1;
    }
    
    .warning-box {
        color: $error;
        border: solid $error;
        padding: 1;
        margin-bottom: 2;
    }
    
    #summary-log {
        height: 1fr;
        min-height: 10;
        border: solid $primary-background;
        background: $background;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("📷 PHOTOREC RECOVERY WIZARD", classes="header-title")
        
        with ContentSwitcher(initial="step1"):
            # Step 1: Source Selection
            with Vertical(id="step1", classes="wizard-step"):
                yield Label("Step 1: Select Source Device", classes="step-title")
                yield Label("Choose the physical disk or partition to recover files FROM.", classes="step-desc")
                yield Select([], id="sel-source", prompt="Select Source")
                with Horizontal(classes="action-row"):
                    yield Button("Next", id="btn-to-step2", variant="primary")

            # Step 2: Destination Selection
            with Vertical(id="step2", classes="wizard-step"):
                yield Label("Step 2: Select Destination Folder", classes="step-title")
                yield Label("⚠️ IMPORTANT: The destination MUST be on a DIFFERENT drive to prevent data overwriting.", classes="warning-box")
                yield Select([], id="sel-dest", prompt="Select destination mount")
                yield Input(placeholder="Subfolder name (optional)", id="input-subfolder")
                with Horizontal(classes="action-row"):
                    yield Button("Back", id="btn-to-step1")
                    yield Button("Next", id="btn-to-step3", variant="primary")

            # Step 3: File Types
            with Vertical(id="step3", classes="wizard-step"):
                yield Label("Step 3: File Type Selection (Optional)", classes="step-title")
                yield SelectionList(
                    ("jpg", "JPG Images", True),
                    ("png", "PNG Images", True),
                    ("pdf", "PDF Documents", True),
                    ("doc", "Office Docs", True),
                    ("mp4", "Video Files", True),
                    ("zip", "Archives", True),
                    id="list-types"
                )
                with Horizontal(classes="action-row"):
                    yield Button("Back", id="btn-to-step2")
                    yield Button("START RECOVERY", id="btn-start-photorec", variant="success")

            # Step 4: Execution & Feedback
            with Vertical(id="step4", classes="wizard-step"):
                yield Label("Step 4: Recovery in Progress", classes="step-title")
                yield Log(id="summary-log", highlight=True)
                with Horizontal(classes="action-row"):
                    yield Button("Finish", id="btn-finish", variant="primary", disabled=True)

        with Horizontal(classes="action-bar"):
            yield Button("Cancel Wizard", id="btn-cancel")

    def on_mount(self):
        self.refresh_sources()
        self.refresh_destinations()

    def refresh_sources(self):
        parts = get_partitions()
        opts = []
        for p in parts:
            opts.append((f"{p['name']} ({p['size']}) - {p.get('fs', 'unknown')}", p['path']))
        
        # Add physical disks too
        try:
            res = subprocess.run(["lsblk", "-dno", "NAME,PATH,SIZE,MODEL"], capture_output=True, text=True)
            for line in res.stdout.strip().splitlines():
                parts_ls = line.split(None, 3)
                if len(parts_ls) >= 3:
                     opts.append((f"{parts_ls[0]} ({parts_ls[2]}) - {parts_ls[3] if len(parts_ls)>3 else 'Disk'}", parts_ls[1]))
        except: pass

        self.query_one("#sel-source", Select).set_options(opts)

    def refresh_destinations(self):
        # Only allow mounted writable areas
        opts = []
        try:
            with open("/proc/mounts", "r") as f:
                for line in f:
                    parts = line.split()
                    if len(parts) >= 2 and parts[1].startswith("/mnt/"):
                        opts.append((f"{parts[1]} ({parts[0]})", parts[1]))
        except: pass
        
        if not opts:
            opts.append(("/mnt/recovery (Default)", "/mnt/recovery"))

        self.query_one("#sel-dest", Select).set_options(opts)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        switcher = self.query_one(ContentSwitcher)
        
        if btn == "btn-cancel":
            self.app.action_nav_forensics()
        elif btn == "btn-to-step2":
            if not self.query_one("#sel-source", Select).value:
                self.notify("Select a source device", severity="error")
                return
            switcher.current = "step2"
        elif btn == "btn-to-step1":
            switcher.current = "step1"
        elif btn == "btn-to-step3":
            if not self.query_one("#sel-dest", Select).value:
                 self.notify("Select a destination mount", severity="error")
                 return
            switcher.current = "step3"
        elif btn == "btn-to-step2":
            switcher.current = "step2"
        elif btn == "btn-start-photorec":
            self.start_recovery()
        elif btn == "btn-finish":
            self.app.action_nav_forensics()

    def start_recovery(self):
        source = self.query_one("#sel-source", Select).value
        dest = self.query_one("#sel-dest", Select).value
        sub = self.query_one("#input-subfolder", Input).value
        types = self.query_one("#list-types", SelectionList).selected
        
        full_dest = os.path.join(dest, sub) if sub else dest
        
        self.query_one(ContentSwitcher).current = "step4"
        log = self.query_one("#summary-log", Log)
        log.write_line(f"Starting PhotoRec Recovery...")
        log.write_line(f"Source: {source}")
        log.write_line(f"Destination: {full_dest}")
        log.write_line(f"Types: {', '.join(types)}")
        
        # Build command
        # Note: PhotoRec usually drops into interactive mode even with /cmd.
        # For a truly automated "Wizard", we'd need to use /cmd effectively or run it as native tool.
        # Here we'll launch it as a native tool since it's ncurses-based and complex to stream.
        
        cmd = ["sudo", "photorec", "/d", full_dest, "/cmd", source, "search"]
        
        if os.environ.get("BASELINE_MOCK"):
             log.write_line("Mock: Initializing file carving...")
             log.write_line("Mock: Found 12 JPGs, 3 PDFs.")
             log.write_line("Mock: Recovery finished.")
             self.query_one("#btn-finish").disabled = False
             self.notify("Recovery complete (Mock)")
             return

        # PhotoRec is too interactive for a simple Log widget generally,
        # but the /cmd flag helps. We'll try running it and returning.
        self.app.run_native_tool(cmd, "PhotoRec Execution")
        self.query_one("#btn-finish").disabled = False
        self.notify("PhotoRec session completed.")
