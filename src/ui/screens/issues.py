from textual.screen import ModalScreen
from textual.widgets import DataTable, Button, Label
from textual.containers import Container, Horizontal
from lib.scan_tracker import ScanTracker

class IssueListScreen(ModalScreen):
    CSS = """
    IssueListScreen {
        align: center middle;
        background: rgba(0,0,0,0.5);
    }
    #issue-dialog {
        width: 80%;
        height: 80%;
        border: heavy $accent;
        background: $surface;
        padding: 1;
    }
    DataTable {
        height: 1fr;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface-lighten-1;
    }
    .dialog-title {
        text-align: center;
        text-style: bold;
        padding-bottom: 1;
        width: 100%;
        color: $warning;
    }
    .dialog-actions {
        height: auto;
        align: right middle;
    }
    Button {
        margin-left: 1;
    }
    """
    
    def compose(self):
        with Container(id="issue-dialog"):
            yield Label("⚠️ SYSTEM ISSUES INSPECTOR", classes="dialog-title")
            yield DataTable(header_height=1, cursor_type="row", zebra_stripes=True)
            with Horizontal(classes="dialog-actions"):
                yield Button("Select & Inspect", id="btn-fix", variant="primary", disabled=True)
                yield Button("Dismiss", id="btn-dismiss", variant="error", disabled=True)
                yield Button("Dismiss All", id="btn-clear", variant="error")
                yield Button("Close", id="btn-close", variant="default")

    def on_mount(self):
        table = self.query_one(DataTable)
        table.add_columns("Severity", "Time", "Message")
        self.refresh_list()

    def refresh_list(self):
        table = self.query_one(DataTable)
        table.clear()
        
        # Reset selection state
        self.query_one("#btn-fix").disabled = True
        self.query_one("#btn-dismiss").disabled = True
        
        tracker = ScanTracker()
        journal = tracker.get_journal()
        # Filter only Warnings/Errors? Or show all? User asked for "warnings".
        # Let's show everything but sort by severity?
        # Journal is usually chronological.
        # We'll filter for Severity > INFO if we want to reduce noise, but usually just show all.
        self.issues = journal 
        
        for idx, item in enumerate(journal):
            sev = item.get("severity", "INFO")
            msg = item.get("message", "")
            ts = item.get("timestamp", "")
            if "T" in ts:
                ts = ts.split("T")[1][:8] # HH:MM:SS
            table.add_row(sev, ts, msg, key=str(idx)) # Key is just unique ID
            
        table.focus()

    def on_data_table_row_selected(self, event):
        # Triggered by Enter key or click
        self.action_select_inspect()

    def on_data_table_row_highlighted(self, event):
        # Enable buttons when row is highlighted (navigated to)
        self.query_one("#btn-fix").disabled = False
        self.query_one("#btn-dismiss").disabled = False

    def on_button_pressed(self, event):
        if event.button.id == "btn-close":
            self.dismiss()
        elif event.button.id == "btn-fix":
            self.action_select_inspect()
        elif event.button.id == "btn-dismiss":
            self.action_dismiss_selected()
        elif event.button.id == "btn-clear":
            self.action_clear_all()

    def action_select_inspect(self):
        table = self.query_one(DataTable)
        row_idx = table.cursor_row
        if row_idx < 0 or row_idx >= len(self.issues): return
        
        issue = self.issues[row_idx]
        msg = issue.get("message", "")
        
        # Close this modal, then launch AI Terminal
        self.dismiss(result={"action": "inspect", "prompt": f"Analyze and fix system issue: {msg}"})

    def action_dismiss_selected(self):
        table = self.query_one(DataTable)
        row_idx = table.cursor_row
        if row_idx < 0 or row_idx >= len(self.issues): return
        
        # We must use the REAL index in the tracker.
        # Since we listed ALL journal items in order, row_idx == tracker index.
        # IF we filtered, it would be different.
        # Currently we list ALL (self.issues = journal).
        
        tracker = ScanTracker()
        tracker.dismiss_issue(row_idx)
        
        self.refresh_list()
        
        # Update App Header too? App header updates on timer usually, but we want immediate.
        # We can't reach app header easily here. But when we close, app normally updates?
        self.refresh_list()

    def action_clear_all(self):
        tracker = ScanTracker()
        tracker.clear_journal()
        self.refresh_list()
