from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Label, Button, TabbedContent, TabPane, Static, Input, RichLog, DataTable
from textual.containers import Container, Vertical, Horizontal, VerticalScroll
from textual.binding import Binding
from ui.icons import Icons
import os
import subprocess
import shlex
import threading
from lib.gemini_client import GeminiClient
from lib.runner import SafetyLevel
from ui.modals.safety_gate import SafetyGateModal

class TerminalScreen(Screen):
    """
    Unified Terminal Interface (Full Screen Overlay).
    Tab 1: Embedded Shell (Basic commands, copy-able output)
    Tab 2: AI Command Assistant (Embedded AI Hub)
    """
    BINDINGS = [
        Binding("escape", "back", "Back"),
        Binding("ctrl+v", "paste_input", "Paste"),
    ]
    
    def __init__(self):
        super().__init__()
        self.cwd = os.getcwd()
        self.ai_client = GeminiClient()
        self.ai_provider = "auto"  # Values: auto, gemini, opencode
        self.ai_mode = "chat"      # Values: agentic (executes tools), chat (text only)
        self.session_resume = True  # If True, resumes previous session for memory
        self._pending_agentic: tuple[str, bool | str] | None = None

    CSS = """
    #term-header-row {
        height: 3;
        background: $surface;
        color: $accent;
        padding: 0 1;
        border-bottom: solid $primary-background;
        align: left middle;
    }

    #term-header-row Button {
        margin: 0 1;
    }

    .header-status {
        color: $text-muted;
        margin-left: 2;
    }

    #term-split-container {
        height: 1fr;
    }

    #pane-chat {
        height: 70%;
        border-bottom: solid $primary;
    }

    #pane-prompt {
        height: auto;
        padding: 1;
    }

    #chat-log {
        height: 1fr;
        background: $background;
        border: none;
    }

    .prompt-row {
        height: 3;
        margin-bottom: 1;
    }

    #ai-input {
        width: 1fr;
        border: solid $accent;
    }

    .btn-send {
        width: 12;
    }

    .hub-toolbar {
        height: 3;
        background: $surface;
        padding: 0 1;
        align: left middle;
    }

    .hub-toolbar Button {
        margin-right: 1;
        height: 1;
    }

    .prompt-builder-row {
        height: 3;
        padding: 0 1;
        background: $surface-lighten-1;
        margin-bottom: 1;
    }
    
    .prompt-builder-label {
        color: $secondary;
        width: auto;
        padding-top: 1;
    }

    .prompt-builder-input {
        width: 1fr;
    }

    .shell-pane {
        height: 1fr;
        background: $surface;
        border-top: solid $primary;
    }

    .layout-full-chat #pane-shell { display: none; }
    .layout-full-chat #pane-chat { height: 1fr; }

    .layout-split #pane-chat { height: 1fr; width: 1fr; }
    .layout-split #pane-shell { height: 1fr; width: 1fr; border-left: solid $primary; }
    .layout-split { layout: horizontal; }

    .session-toolbar {
        height: auto;
        padding: 1;
    }

    .session-toolbar Button {
        margin-right: 1;
    }

    #sessions-table {
        height: 1fr;
    }
    """

    def compose(self) -> ComposeResult:
        is_mock = os.environ.get("BASELINE_MOCK")
        title = "🤖 AI TERMINAL HUB (MOCK)" if is_mock else "🤖 AI TERMINAL HUB"
        
        # 1. Single-Line Header
        with Horizontal(id="term-header-row"):
            yield Label(title, id="lbl-hub-title")
            yield Label(f" | Provider: {self.ai_provider.upper()}", id="lbl-hub-provider", classes="header-status")
            yield Button("AI: Auto", id="btn-toggle-provider", variant="success")
            yield Button("Mode: Chat", id="btn-toggle-mode", variant="default")
            yield Button("Layout: Split", id="btn-toggle-layout", variant="primary")
            yield Button("💧 Hydrate", id="btn-hydrate", variant="success")
            yield Button("Back", id="btn-back", variant="error")

        # 2. Main Content Split (Default to layout-split)
        with Container(id="term-split-container", classes="layout-split"):
            # AI PANE (Left / Top)
            with Vertical(id="pane-chat"):
                with TabbedContent(initial="tab-chat"):
                    with TabPane("AI Assistant", id="tab-chat"):
                        yield RichLog(id="chat-log", markup=True, highlight=True, auto_scroll=True, wrap=True)
                    with TabPane("Sessions", id="tab-sessions"):
                        with Vertical():
                            yield Label("📂 Gemini CLI Sessions", classes="section-sub")
                            with Horizontal(classes="session-toolbar"):
                                yield Button("🔄 Refresh", id="btn-session-refresh", variant="primary")
                                yield Button("▶️ Resume Selected", id="btn-session-resume", variant="success")
                                yield Button("🗑️ Delete Selected", id="btn-session-delete", variant="error")
                            yield DataTable(id="sessions-table")
                    with TabPane("Providers", id="tab-providers"):
                        with Vertical():
                            yield Label("🔌 AI CLI Provider Registry", classes="section-sub")
                            yield Label("Modular system for managing AI CLI backends", classes="dim-label")
                            with Horizontal(classes="session-toolbar"):
                                yield Button("🔄 Refresh", id="btn-provider-refresh", variant="primary")
                            yield DataTable(id="providers-table")
                    with TabPane("Context Info", id="tab-context"):
                        with VerticalScroll(id="context-scroll"):
                            yield Label("Attached System Context:", classes="section-sub")
                            yield Label("Loading...", id="lbl-context-dump")
                    with TabPane("Command Help", id="tab-help"):
                        yield Label("Common Commands:", classes="section-sub")
                        yield Label("• mount /dev/sdX /mnt\n• fdisk -l\n• journalctl -xe\n• blkid", classes="help-list")
            
            # SHELL PANE (Right / Bottom)
            with Vertical(id="pane-shell", classes="shell-pane"):
                yield RichLog(id="term-log", markup=True, highlight=True, auto_scroll=True, wrap=True)
                yield Input(placeholder=f"[{self.cwd}] $ Shell command...", id="term-input")

        # 3. Prompt & Toolbar Area
        with Vertical(id="pane-prompt"):
            with Horizontal(classes="prompt-row"):
                yield Input(placeholder="Ask AI anything...", id="ai-input")
                yield Button("SEND ➔", id="btn-send-ai", variant="success", classes="btn-send")
            
            with Horizontal(classes="hub-toolbar"):
                yield Button("🆕 New Session", id="btn-new-session")
                yield Button("📊 Summarize", id="btn-summarize")
                yield Button("💡 Suggestions", id="btn-suggest")
                yield Button("📋 Copy", id="btn-copy")
                yield Button("⚙️ Builder", id="btn-builder")
                yield Button("💾 Export", id="btn-export")

    def action_reload_settings(self):
        """Refresh settings from Vault (e.g. after unlock)."""
        from lib.persistence import get_setting
        
        # 1. Reload Auto-Save
        try:
            interval = int(get_setting("chat_backup_interval", 5))
            # Cancel existing timer if any
            # Textual timers can't be easily found by ID unless stored.
            # We'll just overwrite logic next run or... 
            # Actually, we should just update the internal state and let the timer run?
            # Or restart it.
            self.query_one("#chat-log").write(f"[dim]Settings Reloaded: Auto-save {interval}m[/]\n")
        except:
            pass
            
        # 2. Re-check API Key
        self.check_api_status()

    def on_mount(self):
        from lib.persistence import get_setting
        
        # Load Provider Preference
        self.ai_provider = get_setting("ai_provider", "auto")
        
        # Apply History Limits
        try:
            self.query_one("#chat-log").max_lines = int(get_setting("ai_history_limit", 10000))
            self.query_one("#term-log").max_lines = int(get_setting("term_history_limit", 10000))
        except:
            pass
        
        self.query_one("#chat-log").write(f"[bold cyan]Baseline AI HUB Initialized.[/]\nUsing provider: {self.ai_provider}\n")
        self.query_one("#term-log").write(f"[dim]Embedded Shell Ready. CWD: {self.cwd}[/]\n")
        self.check_api_status()
        self.call_after_refresh(self.query_one("#ai-input").focus)
        
        # Periodic Auto-Save
        try:
            interval = int(get_setting("chat_backup_interval", 5))
            if interval > 0:
                self.set_interval(interval * 60, self.action_auto_save)
                self.query_one("#chat-log").write(f"[dim]Auto-save enabled: Every {interval} mins[/]\n")
        except:
             self.set_interval(300, self.action_auto_save)

    def check_api_status(self):
        from lib.persistence import get_setting
        
        # Try loading key from Settings if not set
        if not self.ai_client.api_key:
            key = get_setting("ai_api_key")
            if key:
                self.ai_client.set_api_key(key)
        
        if not self.ai_client.api_key:
            self.ai_client = GeminiClient()
        
        status_lbl = self.query_one("#lbl-hub-provider")
        suffix = " (MOCK)" if os.environ.get("BASELINE_MOCK") else ""
        if self.ai_client.api_key:
            status_lbl.update(f" | Provider: [green]{self.ai_provider.upper()}{suffix}[/]")
        else:
            status_lbl.update(f" | Provider: [red]API Key Missing{suffix}[/]")

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.action_back()
        elif btn == "btn-send-ai":
            self.handle_ai_input(None)
        elif btn == "btn-toggle-layout":
            self.action_toggle_layout()
        elif btn == "btn-toggle-provider":
            self.action_toggle_provider()
        elif btn == "btn-toggle-mode":
            self.action_toggle_mode()
        elif btn == "btn-new-session":
            self.action_new_session()
        elif btn == "btn-session-refresh":
            self.refresh_sessions_list()
        elif btn == "btn-session-resume":
            self.action_resume_session()
        elif btn == "btn-session-delete":
            self.action_delete_session()
        elif btn == "btn-provider-refresh":
            self.refresh_providers_list()
        elif btn == "btn-err-next":
            self.action_send_next_error()
        elif btn == "btn-summarize":
            self.action_summarize()
        elif btn == "btn-suggest":
            self.action_suggest_features()
        elif btn == "btn-builder":
            self.action_prompt_builder()
        elif btn == "btn-export":
            self.action_export_chat()
        elif btn == "btn-copy":
            self.action_copy_last_response()
        elif btn == "btn-hydrate":
            self.action_show_hydration()

    def action_show_hydration(self):
        from ui.screens.hydration import HydrationScreen
        self.app.push_screen(HydrationScreen())

    def action_auto_save(self):
        self.ai_client.save_chat_to_vault()
        self.notify("Chat Session Auto-Saved to Vault", severity="info")

    def action_toggle_layout(self):
        """Cycle: Split -> Full Chat"""
        c = self.query_one("#term-split-container")
        btn = self.query_one("#btn-toggle-layout")
        
        if "layout-split" in c.classes:
            c.remove_class("layout-split")
            c.add_class("layout-full-chat")
            btn.label = "Layout: Full Chat"
        else:
            c.remove_class("layout-full-chat")
            c.add_class("layout-split")
            btn.label = "Layout: Split"

    def action_toggle_provider(self):
        """Cycle: Auto -> Gemini -> OpenCode"""
        if self.ai_provider == "auto":
            self.ai_provider = "gemini"
        elif self.ai_provider == "gemini":
            self.ai_provider = "opencode"
        else:
            self.ai_provider = "auto"
            
        self.query_one("#btn-toggle-provider").label = f"AI: {self.ai_provider.title()}"
        self.check_api_status()
        self.notify(f"AI Provider switched to: {self.ai_provider.upper()}")

    def action_toggle_mode(self):
        """Toggle between Agentic (executes tools) and Chat (text only) modes."""
        if self.ai_mode == "agentic":
            self.ai_mode = "chat"
            variant = "default"
            icon = "💬"
        else:
            self.ai_mode = "agentic"
            variant = "warning"
            icon = "🤖"
        
        btn = self.query_one("#btn-toggle-mode")
        btn.label = f"Mode: {self.ai_mode.title()}"
        btn.variant = variant
        self.notify(f"{icon} AI Mode switched to: {self.ai_mode.upper()}")

    def action_send_next_error(self):
        """Find the first failed task and ask AI about it."""
        from lib.startup import StartupManager, TaskStatus
        mgr = StartupManager()
        failed = [t for t in mgr.tasks.values() if t.status == TaskStatus.FAILURE]
        
        if failed:
            task = failed[0]
            prompt = f"System task '{task.name}' failed with error: '{task.result_message}'. Explain why this happened and suggest a fix."
            self.query_one("#ai-input").value = prompt
            self.handle_ai_input(None)
        else:
            self.notify("No system errors detected in current session.", severity="info")

    def action_summarize(self):
        self.query_one("#ai-input").value = "Summarize the current system health and our chat context."
        self.handle_ai_input(None)

    def action_suggest_features(self):
        self.query_one("#ai-input").value = "Suggest missing features, new security tests, or similar tools for this OS."
        self.handle_ai_input(None)

    def action_export_chat(self):
        path = self.ai_client.save_chat_to_vault()
        self.notify(f"Chat exported to: {path}", severity="success")

    def action_new_session(self):
        """Start a new session without resuming previous conversation."""
        self.session_resume = False
        self.selected_session_id = None
        self.query_one("#chat-log").clear()
        self.query_one("#chat-log").write("[bold green]═══ NEW SESSION STARTED ═══[/]")
        self.query_one("#chat-log").write("[dim]Previous session memory cleared. Next message starts fresh.[/]\n")
        self.notify("Starting new session. Next message will NOT resume previous context.", severity="info")

    def refresh_sessions_list(self):
        """Fetch and display available Gemini CLI sessions."""
        table = self.query_one("#sessions-table", DataTable)
        table.clear(columns=True)
        table.add_columns("#", "Session Title", "Time", "ID")
        table.cursor_type = "row"
        
        threading.Thread(target=self._load_sessions_worker, daemon=True).start()
        self.notify("Loading sessions...", severity="info")
    
    def _load_sessions_worker(self):
        """Background worker to load sessions from CLI."""
        try:
            nvm_dir = os.path.expanduser("~/.nvm")
            nvm_sh = os.path.join(nvm_dir, "nvm.sh")
            result = subprocess.run(
                ["bash", "-c", f'. "{nvm_sh}" && gemini --list-sessions'],
                capture_output=True, text=True, timeout=30
            )
            output = result.stdout
            sessions = []
            import re
            # Parse: "  1. Title (time ago) [uuid]"
            for line in output.split("\n"):
                match = re.match(r"\s*(\d+)\.\s+(.+?)\s+\(([^)]+)\)\s+\[([^\]]+)\]", line)
                if match:
                    idx, title, time_ago, uuid = match.groups()
                    sessions.append((idx, title[:40], time_ago, uuid))
            
            self.app.call_from_thread(self._populate_sessions_table, sessions)
        except Exception as e:
            self.app.call_from_thread(self.notify, f"Error loading sessions: {e}", severity="error")
    
    def _populate_sessions_table(self, sessions):
        """Populate the sessions table with loaded data."""
        table = self.query_one("#sessions-table", DataTable)
        table.clear()
        self.sessions_data = sessions  # Store for later use
        for row in sessions:
            table.add_row(*row)
        self.notify(f"Loaded {len(sessions)} sessions", severity="success")

    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        """Store selected session when row is clicked."""
        if hasattr(self, 'sessions_data') and event.row_key is not None:
            try:
                row_idx = event.cursor_row
                if 0 <= row_idx < len(self.sessions_data):
                    self.selected_session_id = self.sessions_data[row_idx][3]  # UUID
                    self.selected_session_idx = self.sessions_data[row_idx][0]  # Index
                    self.notify(f"Selected session: {self.sessions_data[row_idx][1][:30]}...", severity="info")
            except Exception:
                pass

    def action_resume_session(self):
        """Resume the selected session."""
        if not hasattr(self, 'selected_session_id') or not self.selected_session_id:
            self.notify("Please select a session first (click a row).", severity="warning")
            return
        
        # Use index for resume (e.g., --resume 5)
        idx = getattr(self, 'selected_session_idx', '1')
        self.session_resume_index = idx
        self.query_one("#chat-log").clear()
        self.query_one("#chat-log").write(f"[bold cyan]═══ RESUMING SESSION #{idx} ═══[/]")
        self.query_one("#chat-log").write("[dim]Type your message to continue this conversation.[/]\n")
        self.notify(f"Session #{idx} selected. Next message resumes this session.", severity="success")
        # Switch to AI Assistant tab
        self.query_one(TabbedContent).active = "tab-chat"

    def action_delete_session(self):
        """Delete the selected session."""
        if not hasattr(self, 'selected_session_idx') or not self.selected_session_idx:
            self.notify("Please select a session first (click a row).", severity="warning")
            return
        
        idx = self.selected_session_idx
        threading.Thread(target=self._delete_session_worker, args=(idx,), daemon=True).start()
        self.notify(f"Deleting session #{idx}...", severity="info")
    
    def _delete_session_worker(self, idx):
        """Background worker to delete a session."""
        try:
            nvm_dir = os.path.expanduser("~/.nvm")
            nvm_sh = os.path.join(nvm_dir, "nvm.sh")
            result = subprocess.run(
                ["bash", "-c", f'. "{nvm_sh}" && gemini --delete-session {idx}'],
                capture_output=True, text=True, timeout=30
            )
            if result.returncode == 0:
                self.app.call_from_thread(self.notify, f"Session #{idx} deleted.", severity="success")
                self.app.call_from_thread(self.refresh_sessions_list)
            else:
                self.app.call_from_thread(self.notify, f"Delete failed: {result.stderr[:50]}", severity="error")
        except Exception as e:
            self.app.call_from_thread(self.notify, f"Error: {e}", severity="error")

    # ─────────────────────────────────────────────────────────────────────────────
    # Provider Registry Management
    # ─────────────────────────────────────────────────────────────────────────────
    
    def refresh_providers_list(self):
        """Refresh the providers table from the registry."""
        table = self.query_one("#providers-table", DataTable)
        table.clear(columns=True)
        table.add_columns("Name", "Display Name", "Available", "Agentic", "Sessions")
        table.cursor_type = "row"
        
        try:
            providers = self.ai_client.list_providers()
            for p in providers:
                from ui.icons import Icons
                available_str = Icons.SUCCESS if p.get("available") else Icons.FAILURE
                agentic_str = Icons.SUCCESS if p.get("supports_agentic") else Icons.FAILURE
                sessions_str = Icons.SUCCESS if p.get("supports_sessions") else Icons.FAILURE
                table.add_row(
                    p.get("name", "?"),
                    p.get("display_name", "?"),
                    available_str,
                    agentic_str,
                    sessions_str
                )
            self.notify(f"Loaded {len(providers)} providers", severity="success")
        except Exception as e:
            self.notify(f"Error loading providers: {e}", severity="error")

    def action_copy_last_response(self):
        """Copy the last AI response to clipboard using xclip."""
        if not self.ai_client.history:
            self.notify("No AI responses to copy.", severity="warning")
            return
        
        last_entry = self.ai_client.history[-1]
        text_to_copy = last_entry.get("response", "")
        
        if not text_to_copy:
            self.notify("No response text found.", severity="warning")
            return
        
        try:
            # Try xclip first (most common on Linux)
            proc = subprocess.run(
                ["xclip", "-selection", "clipboard"],
                input=text_to_copy.encode(),
                check=True
            )
            self.notify("📋 Last response copied to clipboard!", severity="success")
        except FileNotFoundError:
            # xclip not installed, try xsel
            try:
                proc = subprocess.run(
                    ["xsel", "--clipboard", "--input"],
                    input=text_to_copy.encode(),
                    check=True
                )
                self.notify("📋 Last response copied to clipboard!", severity="success")
            except FileNotFoundError:
                # No clipboard tool found, save to file instead
                from lib.persistence import get_data_dir
                path = get_data_dir() / "last_response.txt"
                path.write_text(text_to_copy)
                self.notify(f"Clipboard tools not found. Saved to: {path}", severity="info")
        except Exception as e:
            self.notify(f"Copy failed: {e}", severity="error")

    def action_prompt_builder(self):
        """Push a modal to build a structured prompt."""
        from textual.screen import ModalScreen
        
        class PromptBuilderModal(ModalScreen):
            def compose(self) -> ComposeResult:
                with Vertical(classes="modal-container"):
                    yield Label("🛠️ STRUCTURED PROMPT BUILDER", classes="modal-title")
                    
                    with Horizontal(classes="prompt-builder-row"):
                        yield Label("As a:", classes="prompt-builder-label")
                        yield Input(placeholder="e.g. Security Researcher, IT Admin", id="pb-role", classes="prompt-builder-input")
                    
                    with Horizontal(classes="prompt-builder-row"):
                        yield Label("I need to:", classes="prompt-builder-label")
                        yield Input(placeholder="e.g. check for rootkits, recover a partition", id="pb-task", classes="prompt-builder-input")
                    
                    with Horizontal(classes="prompt-builder-row"):
                        yield Label("So that:", classes="prompt-builder-label")
                        yield Input(placeholder="e.g. I can verify system integrity", id="pb-benefit", classes="prompt-builder-input")
                    
                    with Horizontal(classes="modal-buttons"):
                        yield Button("Build & Send", variant="success", id="btn-pb-ok")
                        yield Button("Cancel", id="btn-pb-cancel")

            def on_button_pressed(self, event: Button.Pressed):
                if event.button.id == "btn-pb-ok":
                    role = self.query_one("#pb-role").value
                    task = self.query_one("#pb-task").value
                    benefit = self.query_one("#pb-benefit").value
                    prompt = f"As a {role}, I need you to help me {task} so that {benefit}."
                    self.dismiss(prompt)
                else:
                    self.dismiss(None)

        def on_built(prompt):
            if prompt:
                self.query_one("#ai-input").value = prompt
                self.handle_ai_input(None)

        self.app.push_screen(PromptBuilderModal(), on_built)

    def action_run_code(self):
        """Transfer pending code to shell input (Focus shell)"""
        if hasattr(self, "pending_code") and self.pending_code:
            
            # If in Tabbed mode, ensure Shell tab is active!
            c = self.query_one("#term-split-container")
            if "layout-tabbed" in c.classes:
                self.switch_tab("shell")
            
            # Populate Input
            inp = self.query_one("#term-input")
            inp.value = self.pending_code
            inp.focus()

    def action_paste_input(self):
        """Paste system clipboard into focused input"""
        from lib.clipboard import get_system_text
        text = get_system_text()
        if not text:
            self.notify("Clipboard Empty or Unreadable", severity="warning")
            return
            
        # Determine target input
        # If we clicked a specific paste button, prioritize that logic
        focused = self.app.focused
        
        target = None
        if isinstance(focused, Input):
            target = focused
        elif self.query_one("#term-split-container").has_class("layout-tabbed"):
             # In tabbed mode, guess based on active tab
             if "pane-visible" in self.query_one("#pane-ai").classes:
                 target = self.query_one("#ai-input")
             else:
                 target = self.query_one("#term-input")
        else:
             # Default to term input if none focused? Or simple heuristic
             # Better to notify user "Click input first"
             self.notify("Please focus an input field to paste.", severity="information")
             return

        if target:
            target.value += text
            target.focus()
            self.notify("Pasted from System Clipboard", severity="info")

    def action_copy_output(self):
        """Copy last shell output or AI response"""
        # For now, let's copy the AI's last response if we are in AI mode, 
        # or Shell Log text? Textual RichLog doesn't expose easy text retrieval.
        # Impl: We track history in GeminiClient usage.
        # For Shell, we don't track history easily yet besides the log.
        
        # Simpler: Notify capability for now, or just copy "Last AI Code Block"
        if hasattr(self, "pending_code") and self.pending_code:
             from lib.clipboard import set_text
             set_text(self.pending_code)
             self.notify("Copied last Code Block to Clipboard", severity="success")
        else:
             self.notify("No code block detected to copy.", severity="warning")

    def action_unlock_vault(self):
        from ui.screens.vault_unlock import VaultUnlockScreen
        self.app.push_screen(VaultUnlockScreen(), self.on_vault_unlocked)
        
    def on_vault_unlocked(self, result: bool):
        if result:
            # Re-init client
            self.ai_client = GeminiClient()
            if self.ai_client.api_key:
                self.query_one("#btn-unlock-ai").add_class("hidden")
                self.query_one("#ai-log").write("\n[bold green]Success:[/] Vault unlocked. API Key loaded.")
            else:
                self.query_one("#ai-log").write("\n[bold red]Error:[/] Vault unlocked but no API Key found in store.")

    def action_back(self):
        self.app.pop_screen()

    def on_input_submitted(self, event: Input.Submitted):
        if event.input.id == "term-input":
            self.handle_shell_input(event)
        elif event.input.id == "ai-input":
            self.handle_ai_input(event)

    def handle_ai_input(self, event):
        user_text = self.query_one("#ai-input").value.strip()
        self.query_one("#ai-input").value = ""
        if not user_text: return
        
        log = self.query_one("#chat-log")
        log.write(f"\n[bold green]User:[/] {user_text}")
        
        # Retry grab key if missing
        if not self.ai_client.api_key:
             self.ai_client = GeminiClient()
        
        if not self.ai_client.api_key:
             log.write("[bold red]Error:[/] API Key missing. Please configure in settings.")
             return
             
        # Check for specific session index first (set by "Resume Selected")
        # Then fall back to session_resume (True=latest, False=new)
        if hasattr(self, 'session_resume_index') and self.session_resume_index:
            resume = self.session_resume_index
            self.session_resume_index = None  # Clear after use, subsequent messages use latest
        else:
            resume = self.session_resume
        self.session_resume = True  # Reset for next messages

        if self.ai_mode == "agentic":
            log.write("[yellow]Agentic mode requires approval. Review gate opened...[/]")
            self._pending_agentic = (user_text, resume)
            self.app.push_screen(
                SafetyGateModal(
                    tool_name="AI Agentic Request",
                    safety_level=SafetyLevel.CAUTION,
                    description=(
                        "Agentic mode can execute file/system actions. "
                        "Review your prompt and approve before execution."
                    ),
                    risks=[
                        "AI may propose and execute shell commands",
                        "AI may modify files in the working project",
                        "Results may require manual rollback if undesired",
                    ],
                    undo="Use git diff / git restore and snapshot tools if needed.",
                ),
                self._on_agentic_approval,
            )
            return

        log.write("[dim]AI is thinking...[/]")
        threading.Thread(target=self._ai_worker, args=(user_text, self.ai_mode, resume), daemon=True).start()

    def _on_agentic_approval(self, approved: bool):
        log = self.query_one("#chat-log")
        if not approved:
            log.write("[yellow]Agentic request cancelled by user.[/]")
            self._pending_agentic = None
            return

        if not self._pending_agentic:
            log.write("[red]No pending request to approve.[/]")
            return

        prompt, resume = self._pending_agentic
        self._pending_agentic = None
        log.write("[bold yellow]Approval granted. Executing in agentic mode...[/]")
        log.write("[dim]AI is thinking...[/]")
        threading.Thread(target=self._ai_worker, args=(prompt, "agentic", resume), daemon=True).start()

    def _ai_worker(self, prompt, mode, resume_session=True):
        try:
            # Pass the user-selected provider, mode, and session resume flag
            resp = self.ai_client.generate_content(prompt, backend=self.ai_provider, mode=mode, resume_session=resume_session)
        except Exception as e:
            resp = f"Error: {e}"
        self.app.call_from_thread(self._update_ai_log, prompt, resp)

    def _update_ai_log(self, prompt, response):
        log = self.query_one("#chat-log")
        provider_name = self.ai_provider.upper() if self.ai_provider != "auto" else "AI"
        log.write(f"[bold purple]{provider_name}:[/] {response}")
        self.ai_client.append_history(prompt, response)
        
        # Parse for code blocks (optional, but keep for 'Run' utility if needed)
        import re
        blocks = re.findall(r"```(?:bash|sh)?\n(.*?)\n```", response, re.DOTALL)
        if blocks:
             # We could show a 'Run Code' button or just allow copy-paste
             pass

    def handle_shell_input(self, event):
        cmd_str = event.value.strip()
        inp = self.query_one("#term-input")
        log = self.query_one("#term-log")
        
        inp.value = ""
        
        if not cmd_str:
            return
            
        log.write(f"[bold blue]{self.cwd} $[/] {cmd_str}")
        
        # Handle 'clear'
        if cmd_str == "clear":
            log.clear()
            return
            
        # Handle 'cd'
        if cmd_str.startswith("cd "):
            try:
                target = cmd_str[3:].strip()
                target_path = os.path.abspath(os.path.join(self.cwd, target))
                if os.path.exists(target_path) and os.path.isdir(target_path):
                    self.cwd = target_path
                    log.write(f"Changed directory to: {self.cwd}")
                    inp.placeholder = f"[{self.cwd}] $ Type command..."
                else:
                    log.write(f"[red]cd: {target}: No such directory[/]")
            except Exception as e:
                log.write(f"[red]cd error: {e}[/]")
            return

        # Execute Command
        try:
            # We split safely, but shell=True might be easier for piping support?
            # Security risk? It's a terminal for the user. shell=True is largely fine here.
            # Using subprocess.run for capture.
            
            # Note: interactive tools (vim, top) will hang or fail.
            # We prevent obvious ones?
            blocked = ["vim", "nano", "top", "htop", "less", "man", "ssh"]
            if any(cmd_str.startswith(b) for b in blocked):
                 log.write("[bold yellow]Interactive tools are not supported in Embedded Mode.[/]\nPlease use 'Launch Full Interactive Shell'.")
                 return
                 
            res = subprocess.run(
                cmd_str, 
                shell=True, 
                cwd=self.cwd, 
                stdout=subprocess.PIPE, 
                stderr=subprocess.STDOUT, 
                text=True, 
                timeout=10 # 10s timeout to prevent locking UI
            )
            
            if res.stdout:
                log.write(res.stdout.strip())
            
        except subprocess.TimeoutExpired:
            log.write("[red]Command timed out (10s limit).[/]")
        except Exception as e:
            log.write(f"[red]Execution failed: {e}[/]")

    def launch_shell(self):
        """Suspend Textual and run bash."""
        # Use app.suspend
        self.app.run_native_tool(["bash"], "Interactive Shell")

    def launch_ai_cli(self):
        # Deprecated by embedded chat
        pass
