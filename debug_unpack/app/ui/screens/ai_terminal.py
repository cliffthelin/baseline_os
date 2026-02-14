from textual.app import ComposeResult
from textual.widgets import Label, Button, Input, Static, RichLog
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen, ModalScreen
from textual.binding import Binding
import threading
import subprocess

from lib.gemini_client import GeminiClient
from lib.ai_context import get_system_context

class AITerminalScreen(Screen):
    """
    AI Command Assistant.
    Translates Natural Language -> Shell Command.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
    ]

    CSS = """
    #term-container {
        padding: 2;
        align: center middle;
    }
    #output-log {
        height: 1fr;
        border: solid $secondary;
        background: $surface;
        margin-top: 1;
    }
    .command-box {
        background: $primary-darken-1;
        color: $text;
        padding: 1;
        border: solid $accent;
        text-align: center;
        text-style: bold;
    }
    """

    def __init__(self, initial_prompt=None):
        super().__init__()
        self.initial_prompt = initial_prompt
        self.generated_command = None

    def compose(self) -> ComposeResult:
        yield Label("🤖 AI TERMINAL ASSISTANT", classes="header-title")
        
        with Container(id="term-container"):
            yield Label("Describe what you want to do:", classes="instruction")
            yield Input(placeholder="e.g. 'Mount the NTFS partition on sda3'", id="inp-prompt")
            yield Button("Generate Command", id="btn-gen", variant="primary")
            
            yield Label("", id="lbl-status")
            
            # Result Area
            yield Label("Suggested Command:", classes="category-label")
            yield Label("...", id="lbl-command", classes="command-box")
            
            with Horizontal(classes="action-bar"):
                yield Button("Back", id="btn-back")
                yield Button("⚠️ RUN COMMAND", id="btn-run", variant="warning", disabled=True)
            
            yield Label("Command Output:", classes="category-label")
            yield RichLog(id="output-log")

    def on_mount(self):
        if self.initial_prompt:
            self.query_one("#inp-prompt").value = self.initial_prompt
            self.action_generate()

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-back":
            self.app.switch_dashboard()
        elif event.button.id == "btn-gen":
            self.action_generate()
        elif event.button.id == "btn-run":
            self.action_run()

    def on_input_submitted(self, event: Input.Submitted):
        self.action_generate()

    def action_generate(self):
        prompt = self.query_one("#inp-prompt").value
        if not prompt: return
        
        self.query_one("#lbl-status").update("AI is generating command...")
        self.query_one("#btn-run").disabled = True
        
        threading.Thread(target=self._generate_thread, args=(prompt,), daemon=True).start()

    def _generate_thread(self, user_prompt):
        client = GeminiClient()
        if not client.api_key:
            self.app.call_from_thread(self._update_error, "API Key missing. Please set it in AI Chat.")
            return

        ctx = get_system_context()
        # System Prompt construction
        sys_prompt = (
            f"Context:\n{ctx}\n"
            f"User Request: {user_prompt}\n"
            "Task: Generate a SINGLE Linux shell command to fulfill the request. "
            "Return ONLY the command, no markdown, no explanation. "
            "If multiple commands are needed, join them with &&. "
            "Be extremely careful with destructive commands."
        )
        
        resp = client.generate_content(sys_prompt)
        self.app.call_from_thread(self._update_result, resp.strip())

    def _update_result(self, command):
        # Strip code blocks if present (AI sometimes adds them despite instructions)
        clean_cmd = command.replace("```bash", "").replace("```", "").strip()
        
        self.generated_command = clean_cmd
        self.query_one("#lbl-status").update("Command generated.")
        self.query_one("#lbl-command").update(clean_cmd)
        self.query_one("#btn-run").disabled = False

    def _update_error(self, msg):
        self.query_one("#lbl-status").update(f"Error: {msg}")

    def action_run(self):
        if not self.generated_command: return
        
        log = self.query_one("#output-log")
        log.write(f"$ {self.generated_command}")
        
        # Run in thread
        threading.Thread(target=self._run_thread, args=(self.generated_command,), daemon=True).start()

    def _run_thread(self, cmd):
        try:
            # We use shell=True here because the AI might generate complex pipelines
            # This is risky but standard for an 'AI Terminal'
            proc = subprocess.Popen(
                cmd, 
                shell=True, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.STDOUT, 
                text=True
            )
            
            for line in proc.stdout:
                self.app.call_from_thread(self._append_log, line.strip())
                
            proc.wait()
            self.app.call_from_thread(self._append_log, f"[Exit Code: {proc.returncode}]")
            
        except Exception as e:
            self.app.call_from_thread(self._append_log, f"Execution Error: {e}")

    def _append_log(self, text):
        self.query_one("#output-log").write(text)
