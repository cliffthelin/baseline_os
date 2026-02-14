from textual.app import ComposeResult
from textual.widgets import Label, Button, Input, Static, RichLog, TextArea, TabbedContent, TabPane
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen, ModalScreen
from textual.binding import Binding
import threading
import subprocess
import json

from lib.gemini_client import GeminiClient
from lib.ai_context import get_system_context
import time
import re
from textual.widgets import LoadingIndicator

class AITerminalScreen(Static):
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
    #input-row {
        height: auto;
        dock: top;
        margin-bottom: 1;
    }
    TabbedContent {
        height: 1fr;
    }
    TextArea {
        height: 100%;
        border: none;
    }
    """

    def __init__(self, initial_prompt=None):
        super().__init__()
        self.initial_prompt = initial_prompt
        self.generated_command = None
        self.rollback_script = None
        self.timer = None
        self.start_time = 0
        self.abort_flag = False

    def compose(self) -> ComposeResult:
        yield Label("🤖 AI TERMINAL ASSISTANT", classes="header-title")
        
        with Container(id="term-container"):
            yield Label("Describe what you want to do:", classes="instruction")
            yield Input(placeholder="e.g. 'Mount the NTFS partition on sda3'", id="inp-prompt")
            yield Button("Generate Command", id="btn-gen", variant="primary")
            
            yield Label("", id="lbl-status")
            
            # Status & Controls
            with Horizontal(id="status-row", classes="hidden"):
                yield LoadingIndicator(id="loader")
                yield Label("0.0s", id="lbl-timer")
                yield Button("STOP", id="btn-stop", variant="error")

            # Result Area (Tabbed)
            with TabbedContent(id="results-tabs"):
                with TabPane("Explanation", id="tab-explanation"):
                    yield TextArea("AI explanation will appear here.", id="txt-explanation", read_only=True)
                
                with TabPane("Changes", id="tab-diff"):
                    yield TextArea("", id="txt-diff", read_only=True, language="diff")
                
                with TabPane("Command", id="tab-command"):
                    yield TextArea("", id="txt-command", read_only=True)
                
                with TabPane("Rollback", id="tab-rollback"):
                    yield TextArea("", id="txt-rollback", read_only=True, language="bash")

                with TabPane("Log", id="tab-output"):
                    yield RichLog(id="output-log", markup=True)
            
            with Horizontal(classes="action-bar"):
                yield Button("Back", id="btn-back")
                yield Button("⚠️ RUN COMMAND", id="btn-run", variant="warning", disabled=True)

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
        elif event.button.id == "btn-stop":
            self.action_stop()

    def on_input_submitted(self, event: Input.Submitted):
        self.action_generate()

    def action_generate(self):
        prompt = self.query_one("#inp-prompt").value
        if not prompt: return
        
        self.query_one("#lbl-status").update("⏳ AI is analyzing...")
        self.query_one("#btn-gen").disabled = True
        self.query_one("#inp-prompt").disabled = True
        self.query_one("#btn-run").disabled = True
        
        # Start Visuals
        self.query_one("#status-row").remove_class("hidden")
        self.query_one("#loader").display = True
        self.query_one("#btn-stop").display = True
        
        self.start_time = time.time()
        self.abort_flag = False
        self.timer = self.set_interval(0.1, self._tick)
        
        threading.Thread(target=self._generate_thread, args=(prompt,), daemon=True).start()

    def _tick(self):
        elapsed = time.time() - self.start_time
        self.query_one("#lbl-timer").update(f"{elapsed:.1f}s")
        
    def action_stop(self):
        self.abort_flag = True
        if self.timer: self.timer.stop()
        self.query_one("#lbl-status").update("🛑 Analysis Stopped.")
        self.query_one("#status-row").add_class("hidden")
        self.query_one("#btn-gen").disabled = False
        self.query_one("#inp-prompt").disabled = False

    def _generate_thread(self, user_prompt):
        if self.abort_flag: return
        client = GeminiClient()
        if not client.api_key:
            self.app.call_from_thread(self._update_error, "API Key missing. Please set it in AI Chat.")
            return

        ctx = get_system_context()
        # System Prompt construction
        sys_prompt = (
            f"Context:\n{ctx}\n"
            f"User Request: {user_prompt}\n"
            "SYSTEM INSTRUCTIONS:\n"
            "1. You are an Expert Linux Admin.\n"
            "2. Analyze the request and context carefully.\n"
            "3. Output a JSON object with the following 4 keys (ALL REQUIRED):\n"
            "   - 'explanation': A clear, human-readable explanation of what the command does and why.\n"
            "   - 'diff_preview': A 'diff -u' snippet or list of files/lines changing. Make it clear.\n"
            "   - 'command': The snippet of Bash code to execute.\n"
            "   - 'rollback_script': A Bash script that completely reverses the changes (e.g., restores backups).\n"
            "4. If fixing a file, try to use 'sed' with a safe delimiter (e.g. 'sed -i \"s#old#new#\" file') to handle paths correctly.\n"
            "5. Do NOT output markdown outside the JSON.\n"
        )
        
        try:
            resp = client.generate_content(sys_prompt)
            self.app.call_from_thread(self._update_result, resp.strip())
        except Exception as e:
            self.app.call_from_thread(self._update_error, f"AI Error: {e}")

    def _update_result(self, raw_resp):
        if self.abort_flag: return
        if self.timer: self.timer.stop()
        self.query_one("#status-row").add_class("hidden")

        import re
        import json
        
        # Cleanup
        clean_text = raw_resp
        
        # Strip provider prefix if present
        clean_text = re.sub(r"^\[.*?\]\s*", "", clean_text)
        
        # Remove markdown code blocks
        match = re.search(r"```(?:json)?\s*(.*?)```", clean_text, re.DOTALL)
        if match:
            clean_text = match.group(1).strip()
            
        # Try parse JSON
        explanation = "Could not parse AI response."
        diff = ""
        command = ""
        rollback = ""
        
        try:
            data = json.loads(clean_text)
            explanation = data.get("explanation", "No explanation provided.")
            diff = data.get("diff_preview", "No diff available.")
            command = data.get("command", "")
            rollback = data.get("rollback_script", "# No rollback script provided.")
        except json.JSONDecodeError:
            # Fallback for plain text
            explanation = f"Raw Output (JSON parse failed - Response logic error):\n{clean_text[:500]}..."
            command = clean_text

        self.generated_command = command
        self.rollback_script = rollback
        
        self.query_one("#lbl-status").update("✅ Analysis Complete.")
        
        # Update UI
        self.query_one("#txt-explanation").load_text(explanation)
        self.query_one("#txt-diff").load_text(diff)
        self.query_one("#txt-command").load_text(command)
        self.query_one("#txt-rollback").load_text(rollback)
        
        self.query_one("#btn-run").disabled = False
        self.query_one("#btn-gen").disabled = False
        self.query_one("#inp-prompt").disabled = False
        self.query_one("#btn-gen").label = "Regenerate"

    def _update_error(self, msg):
        if self.timer: self.timer.stop()
        self.query_one("#status-row").add_class("hidden")
        
        self.query_one("#lbl-status").update(f"❌ Error: {msg}")
        self.query_one("#btn-gen").disabled = False
        self.query_one("#inp-prompt").disabled = False

    def action_run(self):
        if not self.generated_command: return
        
        # Switch to Output Tab
        self.query_one("#results-tabs").active = "tab-output"
        
        log = self.query_one("#output-log")
        
        # Save Rollback Script
        if self.rollback_script:
            import os
            from datetime import datetime
            try:
                os.makedirs("undo_scripts", exist_ok=True)
                ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                undo_path = os.path.abspath(f"undo_scripts/undo_{ts}.sh")
                with open(undo_path, "w") as f:
                    f.write("#!/bin/bash\n# Auto-generated Undo Script\n")
                    f.write(self.rollback_script)
                os.chmod(undo_path, 0o755)
                log.write(f"💾 Undo script saved to: {undo_path}\n")
            except Exception as e:
                log.write(f"⚠️ Failed to save undo script: {e}\n")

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
