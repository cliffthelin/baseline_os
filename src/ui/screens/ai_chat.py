from textual.app import ComposeResult
from textual.widgets import Label, Button, Input, RichLog, Header, Footer
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen, ModalScreen
from textual.binding import Binding
from textual.message import Message

from lib.gemini_client import GeminiClient
from lib.ai_context import get_system_context
import threading

class AIKeyModal(ModalScreen):
    """Modal to enter Gemini API Key"""
    CSS = """
    #key-container {
        padding: 2;
        border: thick $accent;
        height: auto;
        width: 60%;
        align: center middle;
        background: $surface;
    }
    """
    def compose(self) -> ComposeResult:
        with Vertical(id="key-container"):
            yield Label("🔑 Enter Gemini API Key", classes="header-title")
            yield Label("Get key at: aistudio.google.com", classes="instruction")
            yield Input(placeholder="AIza...", id="inp-key", password=True)
            with Horizontal(classes="action-bar"):
                yield Button("Cancel", id="btn-cancel")
                yield Button("Save", id="btn-save", variant="primary")

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-cancel":
            self.dismiss(None)
        elif event.button.id == "btn-save":
            key = self.query_one("#inp-key", Input).value
            self.dismiss(key)

class AIChatWidget(Vertical):
    """
    Reusable AI Chat Widget
    """
    CSS = """
    AIChatWidget {
        height: 1fr;
        width: 1fr;
    }
    #chat-log {
        height: 1fr;
        border: solid $secondary;
        background: $surface;
        padding: 1;
        overflow-y: scroll;
    }
    #input-bar {
        height: auto;
        border-top: solid $primary;
        padding: 1;
    }
    .user-msg {
        color: $accent;
        text-style: bold;
    }
    .model-msg {
        color: $text;
    }
    .system-msg {
        color: $text-muted;
        text-style: italic;
    }
    """

    def compose(self) -> ComposeResult:
        yield RichLog(id="chat-log", highlight=True, markup=True)
        
        with Horizontal(id="input-bar"):
            yield Input(placeholder="Ask for help...", id="chat-input")
            yield Button("Send", id="btn-send", variant="primary")
            
        with Horizontal(classes="action-bar"):
            yield Button("Attach Logs", id="btn-logs")
            yield Button("Settings", id="btn-settings")

    def on_mount(self):
        self.client = GeminiClient()
        self._check_key()
        self.log_write("Welcome! I can help you troubleshoot this system. Enter your API Key to start.", "system-msg")

    def _check_key(self):
        if not self.client.api_key:
             # Do not force modal, just warn in log
             self.log_write("⚠ API Key missing. Click 'Settings' to configure.", "system-msg")

    def log_write(self, text, style="model-msg"):
        log = self.query_one("#chat-log", RichLog)
        if style == "user-msg":
            log.write(f"[bold cyan]You:[/]\n{text}")
        elif style == "model-msg":
            log.write(f"[bold green]Gemini:[/]\n{text}")
        else:
            log.write(f"[dim]{text}[/]")
        log.write("") # Spacer

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-send":
            self.send_message()
        elif event.button.id == "btn-logs":
            self.action_attach_logs()
        elif event.button.id == "btn-settings":
            self.action_set_key()

    def on_input_submitted(self, event: Input.Submitted):
        self.send_message()

    def action_set_key(self):
        def set_key_callback(key):
            if key:
                self.client.set_api_key(key)
                self.log_write("API Key saved securely (session only).", "system-msg")
        self.app.push_screen(AIKeyModal(), set_key_callback)

    def action_attach_logs(self):
        self.log_write("Gathering system context...", "system-msg")
        ctx = get_system_context()
        self.log_write(f"Attached Context:\n[dim]{ctx}[/]", "system-msg")
        self.client.append_history(f"Here is the system context:\n{ctx}", "Acknowledged context.")

    def send_message(self):
        inp = self.query_one("#chat-input", Input)
        text = inp.value.strip()
        if not text: return
        inp.value = ""
        
        self.log_write(text, "user-msg")
        self.log_write("Thinking...", "system-msg")
        threading.Thread(target=self._generate_response_thread, args=(text,), daemon=True).start()

    def _generate_response_thread(self, prompt):
        resp = self.client.generate_content(prompt)
        self.app.call_from_thread(self._update_ui_response, resp)

    def _update_ui_response(self, text):
        self.log_write(text, "model-msg")


class AIChatScreen(Vertical):
    """
    Conversational AI Interface (Wrapper).
    """

    
    def compose(self) -> ComposeResult:
        yield Label("🧠 AI RECOVERY ASSISTANT (Gemini)", classes="header-title")
        yield AIChatWidget()
        yield Button("Back", id="btn-back", style="margin: 1;")
            
    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-back":
            self.action_back()

    def action_back(self):
        self.app.switch_dashboard()
