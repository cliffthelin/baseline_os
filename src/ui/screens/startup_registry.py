from textual.app import ComposeResult
from textual.widgets import Static, Label, Button, DataTable, ContentSwitcher, Markdown
from textual.containers import Vertical, Horizontal, VerticalScroll, Container
from textual.screen import ModalScreen
from lib.startup import StartupManager, TaskStatus, StartupTask

class AIFixReviewModal(ModalScreen):
    """Modal for reviewing and approving an AI suggested fix."""
    def __init__(self, task_id: str, fix: str):
        super().__init__()
        self.task_id = task_id
        self.fix = fix

    def compose(self) -> ComposeResult:
        with Vertical(id="modal-container"):
            yield Label(f"🤖 AI RECOMMENDED FIX FOR {self.task_id.upper()}", classes="modal-title")
            yield Markdown(f"The system detected a failure. Gemini suggests the following resolution:\n\n```bash\n{self.fix}\n```")
            yield Label("Would you like to apply this fix now?", classes="modal-prompt")
            with Horizontal(classes="modal-buttons"):
                yield Button("Apply Fix", variant="success", id="btn-apply")
                yield Button("Ignore", variant="error", id="btn-ignore")
                yield Button("Cancel", id="btn-cancel")

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-apply":
            # Logic to execute fix (e.g. via terminal or subprocess)
            self.dismiss(True)
        else:
            self.dismiss(False)

class StartupRegistryScreen(Static):
    """Detail-Only Registry: Shows logs only for explicitly selected services."""
    
    def __init__(self, initial_filter: str = None, initial_task_id: str = None):
        super().__init__()
        self.current_filter = initial_filter
        self.selected_task_id = initial_task_id

    def compose(self) -> ComposeResult:
        yield Label("🛠️ SYSTEM STARTUP REGISTRY & HISTORY", classes="section-title")
        
        with Vertical(id="log-view"):
            yield Label("", id="lbl-log-task", classes="log-task-header")
            with VerticalScroll(id="log-content"):
                yield Markdown("", id="md-logs")
            with Horizontal(classes="log-actions"):
                yield Button("Run Task", id="btn-log-run", variant="primary")
                yield Button("Review Fix", id="btn-log-fix", variant="success", classes="hidden")

        with Horizontal(classes="screen-footer"):
            yield Button("Run All Checks", id="btn-run-all", variant="primary")
            yield Button("Back to Dashboard", id="btn-back")

    def on_mount(self) -> None:
        self.refresh_ui()
        self.set_interval(2.0, self.refresh_ui)

    def refresh_ui(self):
        if self.selected_task_id:
            self.refresh_logs()
        else:
            # Default empty state: No logs showing
            self.query_one("#lbl-log-task").update("SELECT A SERVICE ICON ABOVE TO VIEW LOGS")
            self.query_one("#md-logs", Markdown).update("*Logs are hidden until a specific service is requested.*")

    def refresh_logs(self):
        manager = StartupManager()
        task = manager.get_task(self.selected_task_id)
        if not task: return
        
        self.query_one("#lbl-log-task").update(f"{task.icon} {task.name.upper()} LOGS")
        
        # Build Log Markdown
        md_text = f"### Description\n{task.description}\n\n### Historical Records\n"
        if not task.history:
            md_text += "*No history records found.*"
        else:
            for entry in task.history:
                ts = entry['timestamp'].replace("T", " ")[:19]
                status = entry['status'].upper()
                duration = entry.get('duration', 0.0)
                dur_str = f" ({duration:.1f}s)" if duration > 0 else ""
                color = "green" if status == "SUCCESS" else "red" if status == "FAILURE" else "yellow"
                md_text += f"- **{ts}** | [{color}]{status}{dur_str}[/] | {entry['message']}\n"
        
        self.query_one("#md-logs", Markdown).update(md_text)
        
        # AI Fix Button
        fix_btn = self.query_one("#btn-log-fix")
        if task.suggested_fix:
            fix_btn.remove_class("hidden")
        else:
            fix_btn.add_class("hidden")

    def on_button_pressed(self, event: Button.Pressed):
        manager = StartupManager()
        bid = event.button.id
        
        if bid == "btn-run-all":
            manager.run_all()
            self.notify("Executing all startup checks...")
            
        elif bid == "btn-back":
            from ui.screens.dashboard import Dashboard
            self.app.switch_content(Dashboard())
            
        elif bid == "btn-log-run":
            if self.selected_task_id:
                manager.run_task(self.selected_task_id)
                self.notify(f"Rerunning {self.selected_task_id}...")
            
        elif bid == "btn-log-fix":
            if self.selected_task_id:
                task = manager.get_task(self.selected_task_id)
                if task and task.suggested_fix:
                    self.app.push_screen(AIFixReviewModal(task.task_id, task.suggested_fix), self._on_fix_result)

    def _on_fix_result(self, apply: bool):
        if apply and self.selected_task_id:
             self.notify("Applying fix via Terminal...", severity="success")
             StartupManager().run_task(self.selected_task_id)
