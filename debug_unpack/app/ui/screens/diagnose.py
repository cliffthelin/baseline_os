from textual.app import ComposeResult
from textual.widgets import Label, Button, DataTable, Header, Footer
from textual.containers import Container, Vertical
from textual.screen import Screen
from lib.diagnose import DiagnoseEngine

class DiagnoseScreen(Screen):
    """
    Auto-Diagnose Dashboard.
    Runs system checks and displays pass/fail status.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
        ("r", "rerun", "Rerun Scan"),
    ]

    CSS = """
    #diag-table {
        height: 1fr;
        border: solid $secondary;
    }
    .header-title {
        text-align: center;
        text-style: bold;
        background: $primary;
        color: $text;
        padding: 1;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical():
            yield Label("🩺 AUTO-DIAGNOSE REPORT", classes="header-title")
            yield DataTable(id="diag-table", cursor_type="row")
            with Container(classes="action-bar"):
                yield Button("Back", id="btn-back")
                yield Button("Rerun Scan", id="btn-scan", variant="primary")

    def on_mount(self):
        table = self.query_one(DataTable)
        table.add_columns("Component", "Status", "Details")
        self.run_diagnosis()

    def run_diagnosis(self):
        table = self.query_one(DataTable)
        table.clear()
        
        engine = DiagnoseEngine()
        results = engine.run_checks()
        
        for res in results:
            status = res['status']
            # Colorize status
            status_render = f"[{'green' if status=='PASS' else 'red'}]{status}[/]"
            if status == "WARN": status_render = f"[yellow]{status}[/]"
            if status == "INFO": status_render = f"[blue]{status}[/]"
            
            table.add_row(res['name'], status_render, res['details'])

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-back":
            self.action_back()
        elif event.button.id == "btn-scan":
            self.action_rerun()

    def action_back(self):
        self.app.switch_dashboard()

    def action_rerun(self):
        self.run_diagnosis()
