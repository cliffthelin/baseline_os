from textual.app import ComposeResult
from textual.widgets import Label, Button, Static, Input
from textual.containers import Container, Vertical, Horizontal, Grid, ScrollableContainer
from textual.screen import Screen
import os

class ForensicsScreen(Static):
    """
    Central hub for Forensics & Data Recovery tools.
    Refactored to Tabbed Interface for better organization.
    """

    CSS = """
    ForensicsScreen {
        background: $background;
        padding: 0 1;
    }
    
    .intro-label {
        padding: 1;
        text-align: center;
        color: $text-muted;
    }
    
    .tool-output {
        height: 1fr;
        border: solid $secondary;
        background: $surface;
        margin: 1 0;
        padding: 1;
        overflow-y: scroll;
    }
    
    .action-row {
        height: auto;
        align: center middle;
        margin-bottom: 1;
    }
    
    .status-pass { color: $success; }
    .status-fail { color: $error; }
    .status-warn { color: $warning; }

    .header-title {
        text-align: center;
        background: $surface;
        color: $accent;
        text-style: bold;
        padding: 1;
        border-bottom: solid $primary;
    }

    .forensics-grid {
        grid-size: 3; /* Changed from 2 to 3 for dashboard buttons */
        grid-gutter: 2;
        padding: 2;
        height: auto;
    }
    
    .label-inline {
        width: auto;
        padding-right: 1;
        align: right middle;
    }
    
    TabbedContent {
        height: 1fr;
    }
    TabPane {
        padding: 1;
    }
    """

    BINDINGS = [
        ("escape", "back", "Back"),
    ]

    def compose(self) -> ComposeResult:
        from textual.widgets import TabbedContent, TabPane, Log, SelectionList
        
        yield Label("🔍 FORENSICS & DATA RECOVERY", classes="header-title")
        
        with TabbedContent():
            
            # --- TAB 1: DASHBOARD ---
            with TabPane("Dashboard", id="tab-dash"):
                yield Label("Quick Actions & Status", classes="intro-label")
                with Grid(classes="forensics-grid"):
                     # Quick Launchers
                     yield Button("Run Surface Scanner (Badblocks)", id="btn-badblocks", variant="warning")
                     yield Button("Launch TestDisk (Partition Recovery)", id="btn-testdisk", variant="primary")
                     yield Button("Launch PhotoRec (File Carving)", id="btn-photorec", variant="primary")

            # --- TAB 2: ROOTKIT SCAN ---
            with TabPane("Rootkit Scan", id="tab-rootkit"):
                yield Label("Scans for rootkits, backdoors and local exploits.", classes="intro-label")
                with Horizontal(classes="action-row"):
                    yield Button("Start rkhunter Scan", id="btn-rkhunter-start", variant="success")
                    yield Button("Start chkrootkit", id="btn-chkrootkit-start", variant="success")
                    yield Button("Clear Log", id="btn-pk-clear")
                yield Log(id="log-rootkit", classes="tool-output", highlight=True)

            # --- TAB 3: FILE CARVING ---
            with TabPane("File Recovery", id="tab-recovery"):
                 yield Label("Advanced File Carving (Scalpel / Foremost)", classes="intro-label")
                 with Horizontal(classes="action-row"):
                     yield Label("Target Image/Drive: ", classes="label-inline")
                     yield Input(placeholder="/dev/sdb1 or image.dd", id="inp-carve-target")
                 with Horizontal(classes="action-row"):
                     yield Label("Output Directory: ", classes="label-inline")
                     yield Input(placeholder="/media/baseline/recovery", id="inp-carve-output")
                 with Horizontal(classes="action-row"):
                     yield Button("Start Scalpel", id="btn-scalpel", variant="warning")
                     yield Button("Start Foremost", id="btn-foremost", variant="warning")
                 yield Log(id="log-carve", classes="tool-output")

            # --- TAB 4: VIRUS SCAN ---
            with TabPane("Virus Scan", id="tab-clamav"):
                yield Label("ClamAV Antivirus Scanner", classes="intro-label")
                with Horizontal(classes="action-row"):
                    yield Button("Update Definitions (freshclam)", id="btn-freshclam")
                    yield Button("Scan Home Directory", id="btn-clam-home", variant="success")
                    yield Button("Scan Full System", id="btn-clam-full", variant="error")
                yield Log(id="log-clamav", classes="tool-output")

        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_button_pressed(self, event: Button.Pressed):
        event.stop() # Added to prevent event bubbling
        btn = event.button.id
        if btn == "btn-back":
            self.app.switch_dashboard()
        elif btn == "btn-testdisk":
            self.run_testdisk()
        elif btn == "btn-photorec":
            self.run_photorec_wizard()
        elif btn == "btn-badblocks":
            self.run_surface_scanner()
        elif btn == "btn-rkhunter-start":
            self.run_term_tool("rkhunter --check --rwo", "log-rootkit")
        elif btn == "btn-chkrootkit-start":
            self.run_term_tool("chkrootkit", "log-rootkit")
        elif btn == "btn-freshclam":
            self.run_term_tool("freshclam", "log-clamav")
        elif btn == "btn-clam-home":
            self.run_term_tool("clamscan -r /home", "log-clamav")
        elif btn == "btn-clam-full":
            self.run_term_tool("clamscan -r /", "log-clamav")
        elif btn == "btn-scalpel":
            target = self.query_one("#inp-carve-target").value
            output = self.query_one("#inp-carve-output").value
            if not target or not output:
                 self.notify("Please specify Target and Output", severity="error")
                 return
            self.run_term_tool(f"scalpel {target} -o {output}", "log-carve")
        elif btn == "btn-foremost":
            target = self.query_one("#inp-carve-target").value
            output = self.query_one("#inp-carve-output").value
            if not target or not output:
                 self.notify("Please specify Target and Output", severity="error")
                 return
            self.run_term_tool(f"foremost -i {target} -o {output}", "log-carve")
        elif btn == "btn-pk-clear":
            self.query_one("#log-rootkit", Log).clear()

    def run_term_tool(self, command: str, log_id: str):
        """Run a command and stream output to a specific Log widget."""
        log = self.query_one(f"#{log_id}", Log)
        log.write(f"--- Executing: {command} ---\n")
        
        # In a real app, this should be async/threaded to not block UI
        # For now, we mock or use simple subprocess if fast.
        # Rkhunter/ClamAV are slow, so we should spawn a worker.
        # For this demo, I'll simulate a worker or run it via app.run_in_background if available.
        # But `app.run_native_tool` opens a terminal. The user might prefer embedded logs here.
        # Let's fallback to `run_native_tool` for long running things if we can't stream easily,
        # OR just mock the output for the prototype if tools are missing.
        
        import shutil
        cmd_base = command.split()[0]
        if not shutil.which(cmd_base) and not os.environ.get("BASELINE_MOCK"):
             log.write(f"❌ Error: Command '{cmd_base}' not found.\n")
             return

        # If mocked or missing tools in dev env
        if os.environ.get("BASELINE_MOCK") or not shutil.which(cmd_base):
            self.mock_tool_output(command, log)
            return

        # Real execution (blocking for now, ideal would be threaded)
        # Using app.run_native_tool for big scans is safer for TUI stability
        if "clamscan" in command or "rkhunter" in command or "chkrootkit" in command:
             self.app.run_native_tool(command.split(), f"Tool: {cmd_base}")
             log.write("✅ Launched in external terminal.\n")
        else:
             # Basic implementation
             import subprocess
             try:
                 res = subprocess.run(command.split(), capture_output=True, text=True)
                 log.write(res.stdout)
                 if res.stderr: log.write(f"[red]{res.stderr}[/]")
             except Exception as e:
                 log.write(f"Error: {e}\n")

    def mock_tool_output(self, command, log):
        """Simulate output for demo purposes."""
        import time
        log.write("simulate: Starting mock scan...\n")
        if "rkhunter" in command:
             log.write("[OK] System commands check\n[OK] Hidden files check\n[OK] Network check\n✅ No rootkits found (Mock Result)\n")
        elif "clamscan" in command:
             log.write("Scanning /home...\nScanned 42 files.\nInfected: 0\n✅ Scan Complete (Mock Result)\n")
        else:
             log.write(f"Finished {command}\n")

    def run_testdisk(self):
        # TestDisk is highly interactive ncurses, run it natively
        self.app.run_native_tool(["sudo", "testdisk"], "Partition Recovery (TestDisk)")

    def run_photorec_wizard(self):
        from ui.screens.photorec_wizard import PhotoRecWizard
        self.app.switch_content(PhotoRecWizard())

    def run_surface_scanner(self):
        from ui.screens.badblocks import SurfaceScannerScreen
        self.app.switch_content(SurfaceScannerScreen())
