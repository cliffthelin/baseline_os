from textual.screen import Screen
from textual.widgets import RichLog, Label, Button, Input
from textual.containers import Vertical, Horizontal
import subprocess
import threading
import os
import pty
import select
from rich.text import Text

class StreamingCommandScreen(Screen):
    """
    Executes a command in a PTY (Pseudo-Terminal) and streams output.
    Supports interactive input (sudo passwords, confirmations) and ANSI colors.
    """
    def __init__(self, cmd: list, title: str, password: str = None):
        super().__init__()
        self.cmd = cmd
        self.cmd_title = title
        self.process = None
        self.master_fd = None
        self.password = password
        self.password_sent = False

    CSS = """
    StreamingCommandScreen {
        background: $background;
    }
    #header {
        dock: top;
        height: 3;
        content-align: center middle;
        background: $surface;
        color: $accent;
        text-style: bold;
        border-bottom: solid $primary;
    }
    #cmd-log {
        height: 1fr;
        border: none;
        background: $background;
        padding: 0 1;
        color: $foreground;
        overflow-x: hidden; 
    }
    #cmd-input {
        dock: bottom;
        height: 3;
        border-top: solid $primary;
        margin-bottom: 3; 
    }
    #footer-bar {
        dock: bottom;
        height: 3;
        background: $surface;
        padding: 0 1;
        align: right middle;
    }
    #status-msg {
        width: 1fr;
        color: $text-muted;
    }
    """

    def compose(self):
        yield Label(f"⚙️ {self.cmd_title}", id="header")
        yield RichLog(id="cmd-log", markup=True, highlight=False, auto_scroll=True, wrap=True)
        yield Input(placeholder="Type here to respond to prompts (e.g. Password/YES)...", id="cmd-input")
        with Horizontal(id="footer-bar"):
            yield Label("Initializing PTY...", id="status-msg")
            yield Button("Close", id="btn-close", disabled=True)

    def on_mount(self):
        # Apply History Limit
        try:
            from lib.persistence import get_setting
            limit = int(get_setting("term_history_limit", 10000))
            self.query_one("#cmd-log").max_lines = limit
        except:
            pass
            
        self.run_process()
        # self.query_one("#cmd-input").focus() # Disabled to prevent mouse garble

    def run_process(self):
        threading.Thread(target=self._worker, daemon=True).start()

    def _worker(self):
        log = self.query_one("#cmd-log")
        status = self.query_one("#status-msg")
        
        # Prepare ASKPASS if password provided
        askpass_script = None
        run_cmd = list(self.cmd)
        run_env = os.environ.copy()
        
        if self.password and run_cmd[0] == "sudo":
            try:
                # Create a secure temporary script that echoes the password
                import tempfile
                fd, askpass_script = tempfile.mkstemp()
                with os.fdopen(fd, 'w') as f:
                    f.write(f"#!/bin/sh\necho '{self.password}'\n")
                
                # Make executable
                os.chmod(askpass_script, 0o700)
                
                # Configure Environment
                run_env["SUDO_ASKPASS"] = askpass_script
                
                # Ensure sudo uses ASKPASS (-A)
                if "-A" not in run_cmd:
                    run_cmd.insert(1, "-A")
                    
                # Clean up password from memory
                self.password = None
                
            except Exception as e:
                self.app.call_from_thread(log.write, f"[red]Auth Setup Failed: {e}[/]\n")
                self.app.call_from_thread(self._on_finished, -1)
                return

        self.app.call_from_thread(log.write, f"[dim]Executing: {' '.join(self.cmd)}[/]\n")
        self.app.call_from_thread(status.update, "Running...")
        
        # Open PTY for correct terminal behavior (colors, progress bars)
        master_fd, slave_fd = pty.openpty()
        self.master_fd = master_fd
        
        try:
            self.process = subprocess.Popen(
                run_cmd,
                env=run_env,
                stdin=slave_fd,
                stdout=slave_fd,
                stderr=slave_fd,
                text=True,
                bufsize=0,
                close_fds=True
            )
            os.close(slave_fd)
            
            # Read Output Loop
            while True:
                try:
                    r, _, _ = select.select([master_fd], [], [], 0.1)
                    if master_fd in r:
                        data = os.read(master_fd, 10240)
                        if not data: break
                        
                        # Decode and render
                        text_chunk = data.decode('utf-8', errors='replace')
                        rich_text = Text.from_ansi(text_chunk)
                        self.app.call_from_thread(log.write, rich_text)
                except OSError:
                    break
                
                if self.process.poll() is not None:
                    # Drain remaining
                    try:
                        while True:
                           data = os.read(master_fd, 10240)
                           if not data: break
                           text_chunk = data.decode('utf-8', errors='replace')
                           self.app.call_from_thread(log.write, Text.from_ansi(text_chunk))
                    except: pass
                    break

            self.process.wait()
            ret = self.process.returncode
            self.app.call_from_thread(self._on_finished, ret)
            
        except Exception as e:
            self.app.call_from_thread(log.write, f"\n[bold red]Execution Error: {e}[/]")
            self.app.call_from_thread(self._on_finished, -1)
        finally:
            # Cleanup PTY
            try:
                os.close(master_fd)
            except:
                pass
            # Cleanup ASKPASS script
            if askpass_script and os.path.exists(askpass_script):
                try:
                    os.unlink(askpass_script)
                except:
                    pass

    def on_input_submitted(self, event: Input.Submitted):
        """Send input to PTY."""
        if event.input.id == "cmd-input":
            text = event.value
            event.input.value = ""
            
            if self.master_fd:
                try:
                    # Echo locally (optional, PTY normally echoes back)
                    # self.query_one("#cmd-log").write(f"[cyan]{text}[/]") 
                    
                    # Write to PTY master
                    input_bytes = (text + "\n").encode('utf-8')
                    os.write(self.master_fd, input_bytes)
                except Exception as e:
                    self.query_one("#cmd-log").write(f"[red]Input Failed: {e}[/]")
            else:
                self.query_one("#cmd-log").write("[dim]Process not ready.[/]")

    def _on_finished(self, code):
        status = self.query_one("#status-msg")
        btn = self.query_one("#btn-close")
        inp = self.query_one("#cmd-input")
        
        btn.disabled = False
        btn.focus()
        inp.disabled = True
        
        if code == 0:
            status.update("[bold green]Command Completed Successfully.[/]")
            self.query_one("#cmd-log").write("\n[bold green]✔ Process Finished.[/]")
        else:
            status.update(f"[bold red]Command Failed (Exit Code {code}).[/]")
            self.query_one("#cmd-log").write(f"\n[bold red]✖ Process Failed (Code {code}).[/]")

    def on_button_pressed(self, event):
        if event.button.id == "btn-close":
            self.dismiss()
            
    def action_close(self):
        # Allow closing via binding if finished
        if not self.query_one("#btn-close").disabled:
            self.dismiss()
