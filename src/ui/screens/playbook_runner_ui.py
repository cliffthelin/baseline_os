from textual.app import ComposeResult
from textual.widgets import Label, Button, ProgressBar, Static, ListItem, ListView
from textual.containers import Vertical, Horizontal, Container
from textual.screen import Screen
import asyncio
from lib.runner import SafetyLevel

class PlaybookRunnerUI(Screen):
    """
    Step-by-step execution UI for Playbooks.
    """
    def __init__(self, playbook):
        super().__init__()
        self.playbook = playbook
        self.current_step_idx = 0
        self.results = []

    CSS = """
    PlaybookRunnerUI {
        align: center middle;
        background: $background 80%;
    }
    
    #pb-container {
        width: 80;
        height: 30;
        border: thick $primary;
        background: $surface;
        padding: 1 2;
    }
    
    .pb-title {
        text-align: center;
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }
    
    #step-list {
        height: 15;
        border: solid #333;
        margin: 1 0;
    }
    
    .step-pending { color: $foreground; }
    .step-running { color: $warning; text-style: bold; }
    .step-success { color: $success; }
    .step-failed { color: $error; }
    
    #status-msg {
        height: 3;
        text-align: center;
        margin: 1 0;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical(id="pb-container"):
            yield Label(f"📦 PLAYBOOK: {self.playbook.name}", classes="pb-title")
            yield Label(self.playbook.description)
            
            yield ListView(id="step-list")
            
            yield ProgressBar(total=len(self.playbook.steps), id="pb-progress")
            yield Label("Waiting to start...", id="status-msg")
            
            with Horizontal():
                yield Button("Start Playbook", variant="success", id="btn-start")
                yield Button("Abort", variant="error", id="btn-abort")

    def on_mount(self):
        self.refresh_steps()

    def refresh_steps(self):
        lv = self.query_one("#step-list", ListView)
        lv.clear()
        for i, step in enumerate(self.playbook.steps):
            status = "P" # Pending
            classes = "step-pending"
            if i < self.current_step_idx:
                status = "✓"
                classes = "step-success"
            elif i == self.current_step_idx:
                status = "▶"
                classes = "step-running"
            
            lv.append(ListItem(Label(f"{status} {step.name}"), classes=classes))

    async def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-start":
            event.button.disabled = True
            await self.execute_next_step()
        elif event.button.id == "btn-abort":
            self.dismiss(False)

    async def execute_next_step(self):
        if self.current_step_idx >= len(self.playbook.steps):
            self.query_one("#status-msg").update("✨ Playbook Completed Successfully.")
            await asyncio.sleep(2)
            self.dismiss(True)
            return

        step = self.playbook.steps[self.current_step_idx]
        self.refresh_steps()
        self.query_one("#status-msg").update(f"Running: {step.name}...")

        # Execute step
        if step.type == "tool":
            tool = self.app.registry.get_tool(step.tool_id)
            if not tool:
                self.handle_failure(f"Tool {step.tool_id} not found")
                return

            # Safety Gate check - for playbooks we might want to batch, 
            # but for Phase 1 we use individual guards.
            safety = SafetyLevel(step.safety_level.upper())
            
            # Since app.run_safe pushes a screen, we need to wait for its callback.
            # We wrap app.run_safe in a way that we can await it here.
            success = await self.run_step_with_gate(tool, safety, step.args)
            
            if success:
                self.current_step_idx += 1
                self.query_one("#pb-progress").advance(1)
                await self.execute_next_step()
            else:
                self.handle_failure(f"Step {step.name} failed or was cancelled.")

    async def run_step_with_gate(self, tool, safety, args):
        future = asyncio.get_event_loop().create_future()
        
        def callback(approved):
            if approved:
                # Use the app's standard runner instead of direct subprocess
                # This ensures ScanTracker is updated and execution.log is written.
                cmd = tool.command_template.split() # Simplified for now
                res = self.app.runner.run(cmd, safety, tool_id=tool.tool_id, user_approved=True)
                future.set_result(res["status"] == "completed")
            else:
                future.set_result(False)

        # Push the SafetyGateModal directly
        from ui.modals.safety_gate import SafetyGateModal
        self.app.push_screen(SafetyGateModal(tool.name, safety, tool.description, tool.risks, tool.undo_info), callback)
        
        return await future

    def handle_failure(self, msg):
        self.query_one("#status-msg").update(f"❌ {msg}")
        self.refresh_steps()
        self.query_one("#btn-abort").label = "Close"
        
        # Log failure to ScanTracker for header visibility
        from lib.scan_tracker import ScanTracker
        ScanTracker().increment_scan("failed")
