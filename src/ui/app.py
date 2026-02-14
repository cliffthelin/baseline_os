import sys
import os
import threading

from textual.app import App, ComposeResult
from textual.widgets import Footer, Button, Static, Label
from textual.containers import Container, Horizontal, Vertical, VerticalScroll
from textual.binding import Binding

from ui.screens.dashboard import Dashboard
from ui.screens.color_test import ColorTest

from ui.screens.diagnostics import DiagnosticsScreen
from ui.screens.disks import DiskManagementScreen
from ui.screens.boot_manage import BootManagementScreen
from ui.theme_manager import get_dynamic_tcss_path, ThemeManager
from ui.screens.imaging import ImagingScreen
from ui.screens.forensics import ForensicsScreen
from ui.screens.terminal import TerminalScreen
from ui.screens.connectivity import ConnectivityScreen
from ui.screens.files import FilesScreen
from ui.screens.help import HelpScreen
from ui.screens.settings import SettingsScreen
from ui.screens.vault_unlock import VaultUnlockScreen
from ui.modals.safety_gate import SafetyGateModal
from ui.screens.playbook_runner_ui import PlaybookRunnerUI
from lib.persistence import is_vault_encrypted
from lib.registry import RegistryManager
from lib.runner import SafetyRunner, SafetyLevel


class ApplicationHeader(Static):
    """2nd-Line Centered Header (Title & Status Pipeline)"""
    def compose(self) -> ComposeResult:
        # 1. Top Line: Centered Title
        yield Label("", id="header-alert-banner", classes="header-alert hidden")
        version = getattr(self.app, "VERSION", "0.01")
        
        # Hardware Info Injection
        res_x = os.environ.get("BASELINE_RES_X", "?")
        res_y = os.environ.get("BASELINE_RES_Y", "?")
        bpp = os.environ.get("BASELINE_RES_BPP", "?")
        driver = os.environ.get("BASELINE_GPU_DRIVER", "unknown")
        
        # Local Fallback Detection (if running outside 99_launch.sh)
        if driver == "unknown":
             import subprocess
             try:
                 # Try lspci to find GPU Name
                 out = subprocess.check_output("lspci -mm | grep -i 'vga\\|3d\\|display'", shell=True).decode()
                 # Example: 00:02.0 "VGA compatible controller" "Intel Corporation" "UHD Graphics 620" ...
                 if out:
                      parts = out.strip().split('"')
                      if len(parts) >= 6:
                          vendor = parts[3]
                          model = parts[5]
                          driver = f"{vendor} {model}"
                      else:
                          # Fallback to simple grep
                          out_simple = subprocess.check_output("lspci | grep -i 'vga\\|3d\\|display'", shell=True).decode()
                          if out_simple:
                              driver = out_simple.split(":", 2)[-1].strip()
             except:
                 pass

        if res_x == "?":
             import shutil
             cols, rows = shutil.get_terminal_size()
             res_x = str(cols)
             res_y = str(rows)
             bpp = "TERM" 

        info_str = f"BASELINE OS V{version}  |  RES: {res_x}x{res_y} ({bpp})  |  GPU: {driver}"
        yield Label(info_str, id="header-title")

        # 2. Bottom Line: Centered Status Pipeline
        from ui.icons import Icons
        with Horizontal(id="header-status-area"):
             for s_code, symbol in [("queued", Icons.QUEUED), ("running", Icons.RUNNING), ("success", Icons.SUCCESS), ("failure", Icons.FAILURE)]:
                 with Horizontal(id=f"bucket-{s_code}", classes="status-bucket"):
                     yield Label(symbol, id=f"filter-{s_code}", classes="status-bucket-symbol")
                     with Horizontal(id=f"icons-{s_code}", classes="status-bucket-icons"):
                         pass

    def on_mount(self):
        self.update_stats()
        self.set_interval(0.5, self.update_stats)

    def update_stats(self):
        from lib.startup import StartupManager, TaskStatus
        manager = StartupManager()
        
        status_map = {
            TaskStatus.QUEUED: "queued",
            TaskStatus.RUNNING: "running",
            TaskStatus.SUCCESS: "success",
            TaskStatus.FAILURE: "failure"
        }
        
        # Update Buckets Visibility & Content
        all_s_codes = ["queued", "running", "success", "failure"]
        counts = {s: 0 for s in all_s_codes}
        
        for task in manager.tasks.values():
            s_code = status_map.get(task.status)
            if not s_code: continue
            counts[s_code] += 1
            
            # Find or Create Icon
            icon_id = f"icon-task-{task.task_id}"
            try:
                icon_lbl = self.query_one(f"#{icon_id}", Label)
            except:
                icon_lbl = Label(task.icon, id=icon_id, classes="header-mini-icon")
            
            # Include duration if running or finished
            duration = task.get_duration()
            timer_str = f" {duration:.1f}s" if duration > 0 else ""
            
            # Check if it needs to move
            target_container = self.query_one(f"#icons-{s_code}", Horizontal)
            
            # Update label text with duration
            new_text = f"{task.icon}{timer_str}"
            icon_lbl.update(new_text)

            if icon_lbl.parent != target_container:
                if icon_lbl.parent:
                    icon_lbl.remove()
                target_container.mount(icon_lbl)

        # Update Bucket visibility based on counts
        for s_code in all_s_codes:
            bucket = self.query_one(f"#bucket-{s_code}", Horizontal)
            bucket.display = (counts[s_code] > 0)

        # Check ScanTracker for Global Alerts
        from lib.scan_tracker import ScanTracker
        tracker = ScanTracker()
        stats = tracker.get_scan_stats()
        
        try:
            alert_lbl = self.query_one("#header-alert-banner")
            if stats['failed'] > 0:
                alert_lbl.update(f"❌ {stats['failed']} SYSTEM ERROR(S) DETECTED - CLICK TO INSPECT")
                alert_lbl.remove_class("hidden")
                alert_lbl.remove_class("alert-warning")
                alert_lbl.add_class("alert-critical")
            elif stats['warning'] > 0:
                 alert_lbl.update(f"⚠️ {stats['warning']} SYSTEM WARNING(S) - CLICK TO INSPECT")
                 alert_lbl.remove_class("hidden")
                 alert_lbl.remove_class("alert-critical")
                 alert_lbl.add_class("alert-warning")
            else:
                 alert_lbl.add_class("hidden")
        except:
            pass

    def on_click(self, event) -> None:
        """Handle clicks on the status line."""
        target = getattr(event, "target", None) or getattr(event, "widget", None)
        if not target: return
        
        target_id = getattr(target, "id", "")
        
        # Handle Alert Banner Click
        if target_id == "header-alert-banner":
            from ui.screens.issues import IssueListScreen
            self.app.push_screen(IssueListScreen(), self._handle_issue_action)
            return

    def _handle_issue_action(self, result):
        """Handle result from IssueListScreen."""
        # Update stats regardless (in case of dismissals)
        try:
            self.query_one(ApplicationHeader).update_stats()
        except:
            pass
            
        if result and result.get("action") == "inspect":
            prompt = result.get("prompt")
            self.app.action_ai_terminal(prompt)

        filter_status = None
        task_id = None
        
        # Check target or parents for IDs
        curr = target
        while curr and not (filter_status or task_id):
            tid = getattr(curr, "id", "")
            if tid and tid.startswith("filter-"):
                filter_status = tid.replace("filter-", "")
            elif tid and tid.startswith("icon-task-"):
                task_id = tid.replace("icon-task-", "")
            curr = getattr(curr, "parent", None)
            
        if not (filter_status or task_id):
            return
            
        from ui.screens.startup_registry import StartupRegistryScreen
        self.app.switch_content(StartupRegistryScreen(initial_filter=filter_status, initial_task_id=task_id))

class Sidebar(Container):
    """Left Navigation Mockup"""
    def compose(self) -> ComposeResult:
        
        # Menu
        yield Button("[~] Boot", id="nav-boot", classes="nav-item")
        yield Button("[0] Help & Chat", id="nav-help", classes="nav-item")
        yield Button("[1] Dashboard", id="nav-dashboard", classes="nav-item active")
        yield Button("[2] Files", id="nav-files", classes="nav-item")
        yield Button("[3] Network", id="nav-net", classes="nav-item")
        yield Button("[4] Disks", id="nav-disks", classes="nav-item")
        yield Button("[5] Forensics", id="nav-forensics", classes="nav-item")
        yield Button("[6] Diagnostics", id="nav-diag", classes="nav-item")
        yield Button("[7] Imaging", id="nav-img", classes="nav-item")
        yield Button("[8] Settings", id="nav-settings", classes="nav-item")
        yield Button("[9] Terminal", id="nav-term", classes="nav-item")
        
        # Playbooks
        yield Label(" PLAYBOOKS", classes="sidebar-section")
        yield VerticalScroll(id="playbook-list")

class BaselineApp(App):
    VERSION = "0.01"
    ENABLE_COMMAND_PALETTE = False # Save space
    # Enable mouse-based text selection where possible
    CSS = "RichLog { overflow-x: hidden; }" 

    # Load dynamic theme first (defines variables), then styles (uses them)
    CSS_PATH = [
        get_dynamic_tcss_path(), 
        os.path.join(os.path.dirname(__file__), "styles.tcss")
    ]
    
    def __init__(self, need_setup: bool = False, theme_manager=None):
        super().__init__()
        self.need_setup = need_setup
        self.diag_issue_index = 0
        self.PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
        self.theme_manager = theme_manager if theme_manager is not None else ThemeManager()
    
    BINDINGS = [
        Binding("ctrl+d", "toggle_dark", "Toggle Dark Mode"),
        Binding("ctrl+b", "toggle_sidebar", "Toggle Sidebar"),
        Binding("ctrl+c", "copy_global", "Copy to Clipboard"),
        Binding("ctrl+q", "quit", "Quit"),
        Binding("f1", "view_dashboard", "Dashboard", show=True),
        Binding("f2", "view_disks", "Disks", show=True), 
        Binding("f3", "view_networking", "Network", show=True),
        Binding("f4", "view_repair", "Repair", show=True),
        Binding("f5", "view_imaging", "Imaging", show=True),
        Binding("f6", "view_settings", "Settings", show=True),
        Binding("~", "view_boot", "Boot Handoff", show=True),
        Binding("`", "view_boot", "Boot Handoff", show=False),
        Binding("f9", "screenshot", "Screenshot", show=False),
        Binding("f10", "quit", "Quit", show=False),
        Binding("?", "view_help", "Help", show=True),
        Binding("f8", "view_startup", "Registry", show=True),
    ]

    def compose(self) -> ComposeResult:
        yield ApplicationHeader()
        
        # Main Body
        with Horizontal(id="app-grid"):
            yield Sidebar(id="sidebar")
            yield Container(id="main-workspace")
        
        yield Footer()
        yield Static(id="app-ready-marker", classes="hidden")

    def on_mount(self) -> None:
        if os.environ.get("BASELINE_SAFE_MODE"):
            from ui.modals.safe_mode import SafeModeModal
            # Delay slightly to ensure UI is painted before modal pops
            self.call_later(self.push_screen, SafeModeModal())
            self.notify("Running in Restricted Safe Mode", severity="warning", timeout=10.0)

    def action_toggle_sidebar(self):
        sidebar = self.query_one("#sidebar")
        if sidebar.has_class("collapsed"):
            sidebar.remove_class("collapsed")
        else:
            sidebar.add_class("collapsed")

    def log_problem(self, message: str, severity: str = "error", source: str = "System"):
        """Centralized logging for persistent issues with full traceback context."""
        import inspect
        import traceback
        import sys
        
        # 1. Capture Call Site
        try:
            frame = inspect.currentframe().f_back
            filename = os.path.basename(frame.f_code.co_filename)
            lineno = frame.f_lineno
            source_loc = f"{filename}:{lineno}"
        except:
            source_loc = "unknown"

        # 2. Capture Full Traceback if in exception context
        tb_str = ""
        exc_type, exc_value, exc_traceback = sys.exc_info()
        if exc_type:
            tb_str = "\n" + "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))

        # 3. Construct Detailed Message for Tracker
        detailed_message = f"{message} [{source_loc}]{tb_str}"

        # 4. Log to Tracker
        from lib.scan_tracker import ScanTracker
        tracker = ScanTracker()
        tracker.report_issue(severity, detailed_message, source)
        
        # 5. Visual Feedback (Keep it brief for toast)
        msg_brief = f"{message} [{source_loc}]"
        sev_map = {"error": "error", "warning": "warning", "info": "information"}
        self.notify(msg_brief, severity=sev_map.get(severity.lower(), "information"))
        
        # Force header update
        try:
            self.query_one(ApplicationHeader).update_stats()
        except:
            pass

    async def on_mount(self) -> None:
        # Initialize Registry and Runner
        self.registry = RegistryManager()
        self.runner = SafetyRunner()
        
        # Theme is loaded via CSS_PATH - no manual loading needed
        self.query_one("#main-workspace").mount(Dashboard())

        # Populate Playbooks in Sidebar
        self.refresh_playbooks()
        
        # Ensure only the Dashboard is highlighted in the sidebar
        self.update_active_nav("nav-dashboard")

        # Trigger automatic system checks... BUT WAIT for Vault if needed.
        from lib.startup import StartupManager
        StartupManager.set_app(self) # Register for diagnostic notifications
        
        # 1. Run SAFE checks immediately (Hardware, Network)
        self.notify("Initializing System Health Checks...", severity="information")
        threading.Thread(target=StartupManager().run_safe_tasks, daemon=True).start()
        
        # 2. Check for encrypted vault (or need to create one?)
        # Logic: If vault exists, ask unlock. If not, should we ask create? 
        # User implies we should offer create.
        
        from lib.persistence import is_vault_encrypted, is_vault_configured
        
        if is_vault_encrypted() or is_vault_configured():
             # Block sensitive startup until resolved
             self.push_screen(VaultUnlockScreen(), self._handle_vault_unlock)
        else:
             # No vault, run sensitive immediately (will just skip or verify absence)
             threading.Thread(target=StartupManager().run_sensitive_tasks, daemon=True).start()

    def _handle_vault_unlock(self, success: bool) -> None:
        """Callback for Vault Unlock Screen."""
        from lib.startup import StartupManager
        
        if success:
            self.notify("Vault Access Granted.", severity="success")
            
            # --- REACTIVE SETTINGS RELOAD ---
            # 1. Reload Theme (Settings -> Vault -> ThemeManager)
            try:
                self.theme_manager.reload_from_vault()
                self.action_reload_theme() # Apply CSS
            except Exception as e:
                self.log_problem(f"Theme reload failed: {e}", "warning")
                
            # 2. Reload Display Settings (Vault -> Runtime)
            try:
                from lib.display_manager import apply_kmscon_settings, restart_display_engine
                apply_kmscon_settings()
                # We don't auto-restart display here as it might be jarring/disconnecting
                # just ensure the file is ready for next boot or manual restart
            except Exception as e:
                self.log_problem(f"Display settings reload failed: {e}", "warning")

            # 3. Reload Terminal State (API Key, Backup)
            # Find terminal screen if it exists (might be active or in backstack?)
            # Since we switched Screens to check vault, Terminal might be lost if it wasn't pushed?
            # Actually, Terminal is a Screen now. 
            # We can't easily reach into un-mounted screens, but key will be loaded on mount.
            # If it IS active (unlikely as we are in VaultUnlockScreen), we're good.
            # But wait, we pushed VaultUnlockScreen ON TOP.
            # So the screen below "might" be Terminal.
            
            # Attempt to refresh active screen if it has reload capability
            try:
                 if isinstance(self.screen, TerminalScreen):
                     self.screen.action_reload_settings()
            except:
                 pass

            try:
                self.query_one(ApplicationHeader).update_stats()
            except:
                pass
        else:
            self.notify("Running in Temporary Session Mode.", severity="warning")

        # Immediate Proof of Handoff
        self.notify("Session Verified. Starting Secure Checks...", severity="information")
        
        # Run sensitive checks
        threading.Thread(target=StartupManager().run_sensitive_tasks, daemon=True).start()

        # Override standard Ctrl+C behavior for copy
        self.notify("Ctrl+C is now COPY. Use Ctrl+Q or F10 to Quit.", timeout=5.0)

    async def run_safe(self, cmd: list, safety_level: SafetyLevel, tool_name: str, description: str, risks: list = None, undo: str = None, on_approved=None):
        """
        Runs a command through the safety gating modal.
        """
        def execute_action():
            if on_approved:
                on_approved()
            else:
                res = self.runner.run(cmd, safety_level, tool_id=tool_name, user_approved=True)
                if res["status"] == "completed":
                    self.notify(f"✓ {tool_name} completed successfully.", severity="success")
                else:
                    self.notify(f"✗ {tool_name} failed: {res['result']['stderr']}", severity="error")

        if safety_level == SafetyLevel.SAFE:
            execute_action()
        else:
            self.push_screen(SafetyGateModal(tool_name, safety_level, description, risks, undo),
                             lambda approved: execute_action() if approved else self.notify(f"Operation {tool_name} cancelled by user.", severity="info"))



    async def on_click(self, event) -> None:
        """Globally handle clicks. Hold Shift for OS-level selection."""
        from textual.widgets import Label, Static, RichLog
        target = event.widget
        
        # If user clicks something focusing it enables internal scrolling/selection
        # but we don't want to force-focus on every mouse move if it was a drag.
        if isinstance(target, (Label, Static, RichLog)) and not target.can_focus:
            target.can_focus = True
            
    def action_copy_global(self):
        """Extract text from focused widget and copy to system clipboard."""
        from textual.widgets import Input, TextArea, Static, Label, RichLog, DataTable, Tree
        from lib import clipboard
        
        focused = self.screen.focused
        if not focused:
            return

        text_to_copy = ""
        
        try:
            # 1. Inputs / TextAreas (Selection or Value)
            if isinstance(focused, (Input, TextArea)):
                if hasattr(focused, "selected_text") and focused.selected_text:
                    text_to_copy = focused.selected_text
                else:
                    text_to_copy = focused.value

            # 2. RichLog (Extract all lines)
            elif isinstance(focused, RichLog):
                if hasattr(focused, "lines"):
                     text_to_copy = "\n".join([str(l.text) for l in focused.lines])
                else:
                     # Fallback for dynamic content extraction
                     text_to_copy = focused.renderable._plain_text if hasattr(focused.renderable, "_plain_text") else ""

            # 3. DataTable (Current Cell or Row)
            elif isinstance(focused, DataTable):
                if focused.cursor_cell:
                    text_to_copy = str(focused.get_cell_at(focused.cursor_cell))
                elif focused.cursor_row:
                    row_data = focused.get_row_at(focused.cursor_row)
                    text_to_copy = "\t".join([str(cell) for cell in row_data])

            # 4. Tree (Selected Node text)
            elif isinstance(focused, Tree):
                if focused.cursor_node:
                    text_to_copy = str(focused.cursor_node.label)

            # 5. Static / Label (Clean Renderable text)
            elif isinstance(focused, (Static, Label)):
                r = focused.renderable
                from rich.text import Text
                if isinstance(r, Text):
                    text_to_copy = r.plain
                else:
                    text_to_copy = str(r)

            if text_to_copy:
                clipboard.set_text(text_to_copy)
                sample = text_to_copy[:30].replace("\n", " ") + "..." if len(text_to_copy) > 30 else text_to_copy
                self.notify(f"Copied: '{sample}'")
            else:
                self.notify("Nothing to copy (focus/content empty)", severity="warning")
                
        except Exception as e:
            self.notify(f"Copy Error: {e}", severity="error")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Global handler for buttons including Sidebar navigation and Playbooks."""
        bid = event.button.id
        if not bid: return
        
        # 1. Sidebar Navigation Mapping
        nav_map = {
            "nav-dashboard": self.action_nav_dashboard,
            "nav-files": self.action_nav_files,
            "nav-net": self.action_nav_network,
            "nav-disks": self.action_nav_disks,
            "nav-boot": self.action_nav_boot,
            "nav-diag": self.action_nav_diagnostics,
            "nav-forensics": self.action_nav_forensics,
            "nav-img": self.action_nav_imaging,
            "nav-settings": self.action_nav_settings,
            "nav-term": self.action_nav_terminal,
            "nav-help": self.action_nav_help,
        }
        
        if bid in nav_map:
            nav_map[bid]()
            return

        # 2. Playbook triggers
        if bid.startswith("pb-"):
            self.update_active_nav(bid)
            pb_id = bid[3:].replace("_", ".") # Reverse sanitization
            pb = self.registry.get_playbook(pb_id)
            if pb:
                self.push_screen(PlaybookRunnerUI(pb))
            else:
                self.notify(f"Playbook {pb_id} not found", severity="error")
            return

        # 3. Dedicated Dashboard/Home Buttons
        dash_map = {
            "btn_ai_chat": self.action_nav_help,
            "btn_fix_boot": lambda: self.action_ai_terminal("Analyze boot issues and generate a fix command"),
            "btn_test_ram": lambda: self.action_ai_terminal("Run a memory test using memtester"),
            "btn_backup": lambda: self.action_ai_terminal("Backup the /home directory to an external USB drive"),
            "btn-header-vault": self.action_nav_help,
            "btn-header-health": self.action_nav_diagnostics,
            "btn-header-sug": self.switch_dashboard,
        }

        if bid in dash_map:
            dash_map[bid]()

    def action_switch_dashboard(self):
        self.switch_dashboard()

    def switch_dashboard(self):
        self.action_nav_dashboard()

    def update_active_nav(self, active_id: str):
        """Updates the active state of navigation buttons."""
        try:
            # Clear active state from ALL items (Main + Playbooks)
            for node in self.query(".nav-item"):
                node.remove_class("active")
            for node in self.query(".pb-nav-item"):
                node.remove_class("active")
                
            # Set active state on target
            if active_id:
                try:
                    self.query_one(f"#{active_id}").add_class("active")
                except:
                    pass # Target might not exist
        except Exception as e:
            self.log_problem(f"Nav update failed: {e}", "warning")

    def refresh_playbooks(self):
        """Populate the sidebar with all playbooks from the registry."""
        try:
            container = self.query_one("#playbook-list")
            container.remove_children()
            
            # Sort playbooks by ID or name for consistency
            sorted_pbs = sorted(self.registry.playbooks.values(), key=lambda x: x.name)
            
            for pb in sorted_pbs:
                # Use a compact label or button
                # Sanitize ID for Textual (dots are invalid in widget IDs)
                sanitized_id = pb.playbook_id.replace(".", "_")
                btn = Button(f"› {pb.name}", id=f"pb-{sanitized_id}", classes="pb-nav-item")
                container.mount(btn)
        except Exception as e:
            self.notify(f"Error loading playbooks: {e}", severity="error")

    def action_nav_dashboard(self):
        self.update_active_nav("nav-dashboard")
        self.switch_content(Dashboard())

    def action_nav_files(self):
        self.update_active_nav("nav-files")
        self.switch_content(FilesScreen())

    def action_nav_network(self):
        self.update_active_nav("nav-net")
        self.switch_content(ConnectivityScreen())

    def action_nav_disks(self):
        self.update_active_nav("nav-disks")
        self.switch_content(DiskManagementScreen())

    def action_nav_boot(self):
        self.update_active_nav("nav-boot")
        self.switch_content(BootManagementScreen())

    def action_nav_imaging(self):
        self.update_active_nav("nav-img")
        self.switch_content(ImagingScreen())

    def action_nav_tools(self):
        # Deprecated
        self.action_nav_imaging()

    def run_native_tool(self, cmd: list, title: str = None, env: dict = None) -> None:
        """Run a command using the integrated terminal UI or native suspend."""
        from lib.persistence import get_setting
        
        # Native Terminal Override
        # Default to "0" (Integrated) to keep user inside the App
        if get_setting("use_native_term", "0") == "1":
            with self.suspend():
                os.system('clear')
                if title: print(f"=== {title} ===\n")
                import subprocess
                try:
                    subprocess.run(cmd, env=env)
                except Exception as e:
                    print(f"Error: {e}")
                input("\n[Press Enter to return to Baseline OS...]")
            return

        from ui.screens.streaming_command import StreamingCommandScreen
        from ui.modals.password import PasswordModal
        
        if not title:
            title = " ".join(cmd) if isinstance(cmd, list) else str(cmd)
        
        # Ensure cmd is a list
        if isinstance(cmd, str):
            import shlex
            cmd = shlex.split(cmd)
            
        def launch(pwd=None):
            # If user explicitly cancelled password (pwd is None), we still attempt 
            # run, assuming they might have passwordless sudo or want to type it.
            # (If they hit Cancel, PasswordModal returns None).
            self.push_screen(StreamingCommandScreen(cmd=cmd, title=title, password=pwd))

        # Check for sudo usage
        needs_sudo = cmd and (cmd[0] == "sudo")
        if needs_sudo and not os.environ.get("BASELINE_MOCK"):
             # Push modal, callback traverses to launch
             self.push_screen(PasswordModal(), launch)
        else:
             launch()

    def action_nav_forensics(self):
        self.update_active_nav("nav-forensics")
        self.switch_content(ForensicsScreen())

    def action_nav_diagnostics(self):
        self.update_active_nav("nav-diag")
        self.switch_content(DiagnosticsScreen())

    def action_nav_logs(self):
        # Deprecated logging action, redirect to diagnostics
        self.action_nav_diagnostics()

    def action_nav_settings(self):
        self.update_active_nav("nav-settings")
        self.switch_content(SettingsScreen())

    def action_nav_terminal(self):
        # Launch Terminal as a Full Screen Overlay
        # We do not verify active nav since we are leaving the dashboard context
        self.push_screen(TerminalScreen())

    def action_nav_help(self):
        self.update_active_nav("nav-help")
        # Ensure HelpScreen is loaded. If it's a Screen class, this is technically 'mount(Screen)' which works 
        # but bindings might not. For now, we trust it loads.
        self.switch_content(HelpScreen())

    def action_quit(self):
        from ui.modals.shutdown import ShutdownModal
        self.push_screen(ShutdownModal())

    def action_ai_chat(self):
        """Launch AI Chat Screen"""
        from ui.screens.ai_chat import AIChatScreen
        # We push it as a full screen or switch content? 
        # Plan said Chat Screen. Let's switch content to keep sidebar? 
        # Or PushScreen for "Modal" feel?
        # User requested AI Chat as a major feature. 
        # Let's switch content to keep consistent layout.
        # But wait, AIChatScreen inherits Screen, so it replaces everything.
        # That's fine.
        self.switch_content(AIChatScreen())

    def action_ai_terminal(self, prompt: str):
        """Launch AI Terminal with a preset prompt"""
        from ui.screens.ai_terminal import AITerminalScreen
        self.switch_content(AITerminalScreen(initial_prompt=prompt))

    # def action_fix_boot(self) -> None:
    #     """Launch the automated boot repair wizard."""
    #     # DEPRECATED: Replaced by AI Terminal or specific BootRepairScreen
    #     pass

    def action_reload_theme(self):
        """Force reload of the dynamic theme CSS."""
        try:
             self.theme_manager.generate_tcss() # Re-generate the CSS file
             path = get_dynamic_tcss_path()
             if os.path.exists(path):
                 self.stylesheet.read(path)
                 self.refresh_css()
                 self.notify("Theme Updated")
             else:
                 self.notify("Theme file not found", severity="error")
        except Exception as e:
             self.notify(f"Reload failed: {e}", severity="error")

    def switch_content(self, screen_widget):
        content = self.query_one("#main-workspace")
        content.remove_children()
        content.mount(screen_widget)


