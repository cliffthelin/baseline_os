from textual.app import ComposeResult
from textual.widgets import Static, Label, Button, DataTable, RichLog, TabbedContent, TabPane
from textual.containers import Container, Vertical, Horizontal, Grid, VerticalScroll
from textual.screen import Screen
from textual.binding import Binding
import subprocess
import time

from lib.boot_tracker import BootTracker
import lib.clamav as clamav
import lib.storage as storage

class IssueWidget(Static):
    """Card representing a single diagnostic issue with actions."""
    def __init__(self, entry: dict, index: int):
        super().__init__(classes="issue-card")
        self.entry = entry
        self.idx = index

    def compose(self) -> ComposeResult:
        ts = self.entry.get("timestamp", "")[:19].replace("T", " ")
        sev = self.entry.get("severity", "INFO")
        msg = self.entry.get("message", "")
        src = self.entry.get("source", "System")
        
        sev_class = "issue-sev-error" if sev == "ERROR" else "issue-sev-warn"
        
        with Horizontal():
            yield Label(f"[{ts}] ", classes="text-muted")
            yield Label(sev, classes=sev_class)
            yield Label(f" from {src}")
            
        yield Label(msg, classes="issue-details")
        
        with Horizontal(classes="issue-actions"):
            yield Button("📋 Copy Trace", id=f"btn-copy-trace-{self.idx}", classes="issue-btn", variant="default")
            yield Button("🤖 Copy AI Request", id=f"btn-copy-ai-{self.idx}", classes="issue-btn", variant="default")
            yield Button("⚡ AI Terminal", id=f"btn-ai-term-{self.idx}", classes="issue-btn", variant="primary")

    def on_button_pressed(self, event: Button.Pressed):
        btn_id = event.button.id
        msg = self.entry.get("message", "")
        sev = self.entry.get("severity", "INFO")
        
        if btn_id.startswith("btn-copy-trace"):
            import pyperclip
            pyperclip.copy(msg)
            self.app.notify("Error trace copied to clipboard")
            
        elif btn_id.startswith("btn-copy-ai"):
            import pyperclip
            prompt = f"System Error Detected:\nSeverity: {sev}\nDetails: {msg}\n\nPlease analyze this error and provide the exact linux commands to fix it."
            pyperclip.copy(prompt)
            self.app.notify("AI Request copied with prompt")
            
        elif btn_id.startswith("btn-ai-term"):
            prompt = f"Analyze and fix this {sev}: {msg}"
            self.app.action_ai_terminal(prompt)

class DiagnosticsScreen(Static):
    """
    Unified Diagnostics & Logging Hub.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
        ("r", "refresh", "Refresh"),
    ]

    CSS = """
    .diag-header {
        text-align: center;
        background: $surface;
        color: $accent;
        text-style: bold;
        padding: 1;
        border-bottom: solid $primary;
    }
    
    .section-title {
        color: $primary;
        text-style: bold;
        margin: 1;
    }
    
    #history-table {
        height: 1fr;
        border: solid $primary-background;
    }

    #journal-scroll {
        height: 1fr;
        border: solid $primary-background;
        background: $surface;
        padding: 1;
        margin: 1 0;
    }
    
    .stats-box {
        height: auto;
        border: solid $secondary;
        padding: 1;
        margin-bottom: 1;
    }
    
    .diag-grid {
        grid-size: 2;
        grid-gutter: 1;
        height: auto;
    }
    
    .sub-action-bar {
        height: 3;
        margin-top: 1;
    }
    
    .diag-footer {
        height: auto;
        margin-top: 1;
        border-top: solid $primary-background;
        padding-top: 1;
    }
    
    .issue-card {
        background: $surface;
        border: solid $primary-background;
        margin-bottom: 1;
        padding: 1 2;
        height: auto;
    }
    
    .issue-card.highlighted {
        border: double $accent;
        background: $primary-background;
    }
    
    .issue-sev-error { color: $error; text-style: bold; }
    .issue-sev-warn { color: $warning; text-style: bold; }
    
    .issue-details {
        color: $text-muted;
        margin-top: 1;
        padding-bottom: 1;
    }
    
    .issue-actions {
        height: 3;
        margin-top: 1;
        align: left middle;
    }
    
    .issue-btn {
        margin-right: 2;
        min-width: 15;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🩺 SYSTEM DIAGNOSTICS", classes="diag-header")
        
        with TabbedContent():
            
            # TAB 1: BOOT HISTORY
            with TabPane("Boot History", id="tab-boot"):
                yield Label("Tracked Boot Attempts & Repairs", classes="section-title")
                yield DataTable(id="history-table", cursor_type="row")
                
                with Horizontal(classes="sub-action-bar"):
                     yield Button("✅ Mark Selected as Effective", id="btn-mark-success", variant="success")
                     yield Button("❌ Mark Selected as Failed", id="btn-mark-fail", variant="error")
                     yield Button("Refresh", id="btn-hist-refresh")

            # TAB 2: SYSTEM LOCKS & HEALTH
            with TabPane("System Health", id="tab-health"):
                yield Label("Hardware Health & System Integrity", classes="section-title")
                with Horizontal(classes="sub-action-bar"):
                    yield Button("🚀 RUN FULL SYSTEM SCAN", id="btn-full-scan", variant="primary")
                    yield Button("Clear Results", id="btn-clear-results")
                
                yield DataTable(id="health-results-table", cursor_type="row")
                
                yield Label("Stress Testing & Manual Tools:", classes="section-title")
                with Grid(classes="diag-grid"):
                    yield Button("🧠 Memory Test (Memtester)", id="btn-memtest")
                    yield Button("🔥 CPU Stress Test", id="btn-stress")
                    yield Button("💾 SMART Disk Check", id="btn-smart")
                    yield Button("📋 Hardware Info (inxi)", id="btn-inxi")
                
                yield Label("Output:", classes="section-title")
                yield RichLog(id="health-log", highlight=True)

            # TAB 3: LOGS
            with TabPane("System Logs", id="tab-logs"):
                yield Label("Journalctl Viewer", classes="section-title")
                with Horizontal(classes="sub-action-bar"):
                     yield Button("Kernel (dmesg)", id="btn-dmesg")
                     yield Button("Errors (p3)", id="btn-err")
                     yield Button("All Logs", id="btn-all")
                yield RichLog(id="sys-log", highlight=True)

            # TAB 4: VIRUS SCAN
            with TabPane("Virus Scan", id="tab-scan"):
                yield Label("ClamAV Malware Protection", classes="section-title")
                
                with Vertical(classes="stats-box"):
                    yield Label("Engine: Checking...", id="clam-status")
                    yield Label("Definitions: Checking...", id="clam-update-time")
                    yield Button("🔄 Update Definitions", id="btn-clam-update", variant="primary")
                
                yield Label("Scan Target:", classes="section-title")
                with Horizontal(classes="scan-actions"):
                     yield Button("🏠 Home", id="btn-scan-home")
                     yield Button("📂 System", id="btn-scan-sys")
                     yield Button("💾 Mounted Disks", id="btn-scan-mnt")
                
                yield Label("Scan Output:", classes="section-title")
                yield RichLog(id="scan-log", highlight=True)

            # TAB 5: PROBLEM JOURNAL
            with TabPane("Problem Journal", id="tab-journal"):
                yield Label("System Warnings & Errors", classes="section-title")
                yield VerticalScroll(id="journal-scroll")
                with Horizontal(classes="sub-action-bar"):
                     yield Button("Clear Journal", id="btn-journal-clear", variant="error")
                     yield Button("Refresh", id="btn-journal-refresh")

        with Horizontal(classes="diag-footer"):
             yield Button("Back", id="btn-back")

    def on_mount(self):
        self.tracker = BootTracker()
        self.init_health_table()
        self.refresh_history()
        self.load_dmesg()
        self.refresh_clam_status()
        self.refresh_journal()

    def init_health_table(self):
        table = self.query_one("#health-results-table", DataTable)
        table.add_columns("Component", "Status", "Details")

    def refresh_clam_status(self):
        installed, ver = clamav.get_engine_status()
        self.query_one("#clam-status", Label).update(f"Engine: {ver}")
        self.query_one("#clam-update-time", Label).update(f"Definitions: {clamav.get_last_update_time()}")

    def refresh_history(self):
        table = self.query_one("#history-table")
        table.clear(columns=True)
        table.add_columns("Time", "OS Target", "Method", "Params", "Status")
        
        # Load fresh
        self.tracker = BootTracker()
        history = self.tracker.get_history()
        
        for idx, entry in enumerate(history):
            # We use index as key to identify for updates (simplified)
            # In a real DB we'd use UUID
            ts = entry.get('timestamp', '')[:19].replace('T', ' ')
            status = entry.get('status', 'Unknown')
            
            # Style status
            if status == "Success":
                 status_styled = f"✅ {status}"
            elif status == "Failed":
                 status_styled = f"❌ {status}"
            else:
                 status_styled = f"⏳ {status}"
                 
            table.add_row(
                ts, 
                entry.get('os', '?'), 
                entry.get('method', '?'), 
                entry.get('params', ''), 
                status_styled,
                key=str(idx) # Negative index logic in tracker is for "last", here we need absolute?
                             # Actually tracker uses list, so we must map table row to list index properly.
                             # But get_history() sorts reverse. 
                             # So row 0 is list index -1 (last added). 
                             # Wait, tracker.history is append list. 
                             # Let's just track the original index if possible.
                             # Simplified: Tracking by content or recreate list.
            )
    def refresh_journal(self):
        try:
            from lib.scan_tracker import ScanTracker
            tracker = ScanTracker()
            journal = tracker.get_journal()
            
            scroll = self.query_one("#journal-scroll", VerticalScroll)
            scroll.remove_children()
            
            for idx, entry in enumerate(journal):
                scroll.mount(IssueWidget(entry, index=idx))
                
            # Check if we need to highlight an issue (from app cycling)
            if hasattr(self.app, "diag_issue_index") and journal:
                target_idx = (self.app.diag_issue_index - 1) % len(journal)
                self.call_after_refresh(self.highlight_issue, target_idx)
        except Exception as e:
            self.app.notify(f"Journal Error: {e}", severity="error")

    def highlight_issue(self, index: int):
        scroll = self.query_one("#journal-scroll", VerticalScroll)
        cards = scroll.query(IssueWidget)
        
        # Reset highlights
        for card in cards:
            card.remove_class("highlighted")
            
        if index < len(cards):
            target = cards[index]
            target.add_class("highlighted")
            target.scroll_visible()
            # Switch to the journal tab if not already there
            self.query_one(TabbedContent).active = "tab-journal"

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.app.switch_dashboard()
        
        # History Actions
        elif btn == "btn-hist-refresh":
            self.refresh_history()
        elif btn == "btn-mark-success":
            self.update_status(success=True)
        elif btn == "btn-mark-fail":
            self.update_status(success=False)
            
        # Health Actions
        elif btn == "btn-memtest":
            self.run_native(["memtester", "100M", "1"], "Memory Test")
        elif btn == "btn-stress":
            self.run_native(["stress-ng", "--cpu", "2", "--timeout", "10s", "--metrics-brief"], "CPU Stress")
        elif btn == "btn-smart":
            self.run_native(["smartctl", "--scan"], "SMART Scan")
        elif btn == "btn-inxi":
            # Sanitize environment to prevent eglinfo crash on NVIDIA + Wayland systems
            import os
            safe_env = os.environ.copy()
            # Unsetting these prevents eglinfo (called by inxi) from trying to connect to a windowing system
            safe_env.pop("WAYLAND_DISPLAY", None)
            safe_env.pop("DISPLAY", None)
            # Force a safe EGL platform for headless/console environment
            safe_env["EGL_PLATFORM"] = "surfaceless"
            self.run_native(["inxi", "-Fxz"], "Hardware Info", env=safe_env)
            
        elif btn == "btn-full-scan":
            self.run_full_system_scan()
        elif btn == "btn-clear-results":
            self.query_one("#health-results-table").clear()
            
        # Log Actions
        elif btn == "btn-dmesg":
            self.run_log(["dmesg", "-T"])
        elif btn == "btn-err":
            self.run_log(["journalctl", "-p", "3", "-n", "100", "--no-pager"])
        elif btn == "btn-all":
            self.run_log(["journalctl", "-n", "100", "--no-pager"])

        # ClamAV Actions
        elif btn == "btn-clam-update":
            self.run_clam_update()
        elif btn == "btn-scan-home":
            self.run_clam_scan("/home", "Home Directory")
        elif btn == "btn-scan-sys":
            self.run_clam_scan("/", "System Root")
        elif btn == "btn-scan-mnt":
            self.run_clam_scan("/mnt", "Mounted Volumes")
            
        # Journal Actions
        elif btn == "btn-journal-refresh":
            self.refresh_journal()
        elif btn == "btn-journal-clear":
            from lib.scan_tracker import ScanTracker
            ScanTracker().clear_journal()
            self.refresh_journal()
            self.app.notify("Journal cleared")

    def run_clam_update(self):
        log = self.query_one("#scan-log")
        log.clear()
        log.write("Updating virus definitions (freshclam)...\n")
        
        def do_update():
            success, msg = clamav.update_definitions()
            if success:
                log.write(f"SUCCESS: {msg}\n")
                self.app.call_from_thread(self.refresh_clam_status)
                self.notify("Virus definitions updated.")
            else:
                log.write(f"FAILED: {msg}\n")
                self.notify("Definition update failed", severity="error")

        import threading
        threading.Thread(target=do_update).start()

    def run_clam_scan(self, path, desc):
        log = self.query_one("#scan-log")
        log.clear()
        log.write(f"Starting {desc} scan: {path}\n")
        
        cmd = clamav.get_scan_command(path)
        log.write(f"Command: {' '.join(cmd)}\n")
        
        def stream_scan():
            import os
            import subprocess
            
            if os.environ.get("BASELINE_MOCK"):
                time.sleep(1)
                log.write("Mock: Scanning files...\n")
                log.write("Mock: /home/user/clean_file.txt: OK\n")
                log.write("Mock: /home/user/EICAR: FOUND\n")
                log.write("Mock: Scan complete. 1 infected found.\n")
                self.notify(f"{desc} Scan Finished")
                return

            try:
                process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
                for line in process.stdout:
                    log.write(line)
                process.wait()
                self.notify(f"{desc} Scan Finished (Code {process.returncode})")
            except Exception as e:
                log.write(f"Scan Error: {e}\n")

        import threading
        threading.Thread(target=stream_scan).start()

    def update_status(self, success: bool):
        # Determine selected row
        table = self.query_one("#history-table")
        try:
            coord = table.cursor_coordinate
            # We need to map visual row to data index.
            # get_history returns reversed list.
            # So row 0 is the LAST item in self.tracker.history
            # row i maps to len(history) - 1 - i
            
            visual_idx = coord.row
            real_idx = len(self.tracker.history) - 1 - visual_idx
            
            if success:
                self.tracker.mark_success(real_idx)
            else:
                self.tracker.mark_failed(real_idx)
            
            self.refresh_history()
            self.notify(f"Updated status for entry {visual_idx+1}")
            
        except Exception as e:
            self.notify(f"Selection error: {e}", severity="error")

    def run_full_system_scan(self):
        from lib.diagnose import DiagnoseEngine
        from lib.scan_tracker import ScanTracker
        
        table = self.query_one("#health-results-table")
        table.clear()
        
        engine = DiagnoseEngine()
        tracker = ScanTracker()
        
        results = engine.run_checks()
        
        # Sort results: FAIL > WARN > INFO > PASS
        severity_map = {"FAIL": 0, "WARN": 1, "INFO": 2, "PASS": 3}
        results.sort(key=lambda x: severity_map.get(x['status'], 99))
        
        passed = 0
        warning = 0
        failed = 0
        
        for res in results:
            status = res['status']
            if status == "PASS": passed += 1
            elif status == "WARN": 
                warning += 1
                tracker.report_issue("WARNING", f"Check {res['name']} warned: {res['details']}", source="Diag")
            elif status == "FAIL": 
                failed += 1
                tracker.report_issue("ERROR", f"Check {res['name']} failed: {res['details']}", source="Diag")
            
            # Colorize status
            status_render = f"[{'green' if status=='PASS' else 'red'}]{status}[/]"
            if status == "WARN": status_render = f"[yellow]{status}[/]"
            if status == "INFO": status_render = f"[blue]{status}[/]"
            
            table.add_row(res['name'], status_render, res['details'])
            
        tracker.update_scan_stats(passed=passed, warning=warning, failed=failed)
        self.notify(f"Scan complete: {passed} Pass, {failed} Fail, {warning} Warn")
        self.refresh_journal()

    def run_native(self, cmd, title, env=None):
        self.app.run_native_tool(cmd, title, env=env)

    def run_log(self, cmd):
        log = self.query_one("#sys-log")
        log.clear()
        log.write(f"Running {' '.join(cmd)}...\n")
        try:
            res = subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT)
            log.write(res)
        except subprocess.CalledProcessError as e:
            log.write(f"Error: {e.output}")
        except Exception as e:
            log.write(f"Failed: {e}")

    def load_dmesg(self):
        # Auto load dmesg on start?
        # self.run_log(["dmesg", "-T"])
        pass
