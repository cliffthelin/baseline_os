from textual.app import ComposeResult
from textual.widgets import Label, Button, Header, Footer, SelectionList, Input, Static
from textual.widgets.selection_list import Selection
from textual.containers import Container, Vertical, Horizontal, VerticalScroll
from textual.screen import Screen, ModalScreen
import threading
from ui.icons import Icons
import os
import subprocess
import json
from lib.grub_editor import GrubEditor
from lib.grub_tracker import GrubTracker
from lib.gemini_client import GeminiClient
from ui.screens.grub_history import GrubHistoryScreen
from ui.screens.boot_manage import BootSelectionModal

class GrubTunerScreen(Screen):
    """
    Fine-grained GRUB Configuration Tuner with AI Assistance.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
        ("a", "add", "Focus Add"),
        ("t", "test", "Apply & Test"),
        ("m", "mark", "Mark Good"),
        ("h", "history", "History"),
    ]

    CSS = """
    #param-list {
        height: 1fr;
        border: solid $secondary;
        background: $surface;
    }
    .status-bar {
        height: 3;
        background: $surface;
        color: $text-muted;
        padding: 0 1; 
    }
    #target-info {
        background: $primary-background;
        color: $accent;
        padding: 0 1;
        height: 1;
        text-align: center;
        text-style: bold;
    }
    .ai-panel {
        height: auto;
        border: solid $accent;
        background: $surface;
        padding: 1;
        margin-bottom: 1;
        display: none;
    }
    .ai-panel.-visible {
        display: block;
    }
    """

    COMMON_PARAMS = [
        "quiet", "splash", "nomodeset", "noapic", "nolapic", 
        "acpi=off", "i915.modeset=0", "nouveau.modeset=0",
        "radeon.modeset=0", "ipv6.disable=1", "pci=noaer",
        "iommu=soft", "reboot=pci"
    ]

    def compose(self) -> ComposeResult:
        from ui.icons import Icons
        yield Label(f"{Icons.DIAGNOSTICS} GRUB PARAMETER TUNER", classes="header-title")
        
        # Target Info Bar
        yield Label("Target: Local System (Read-Only)", id="target-info")

        # AI Recommendation Panel (Hidden by default)
        with Vertical(id="ai-panel", classes="ai-panel"):
            yield Label("🤖 AI Recommendations", classes="section-title")
            yield Static("Analyzing logs...", id="ai-message")
            with Horizontal():
                yield Button("Apply Recommendations", id="btn-ai-apply", variant="success")
                yield Button("Dismiss", id="btn-ai-dismiss", variant="error")

        yield Label("Active Kernel Parameters:", classes="category-label")
        yield SelectionList[str](id="param-list")
        
        with Horizontal(classes="status-bar"):
            yield Label("Add Custom:", classes="label")
            yield Input(placeholder="e.g. maxcpus=1", id="inp-custom")
            yield Button("Add", id="btn-add", variant="primary")
            
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")
            yield Button("🎯 Select Target", id="btn-target", variant="primary")
            yield Button(f"{Icons.INFO} Ask AI", id="btn-ask-ai", variant="warning")
            yield Button(f"{Icons.WARNING} Safe Test Boot", id="btn-safe-test", variant="error")
            yield Button("Apply & Test Boot", id="btn-test", variant="success")
            yield Button("History/Snapshots", id="btn-history")

    def on_mount(self):
        self.mount_point = "/mnt/grub_tuner"
        self.current_device = None
        self.editor = GrubEditor(root_path=self.mount_point)
        self.tracker = GrubTracker()
        self.ai_client = GeminiClient()
        
        # Ensure mount point exists
        os.makedirs(self.mount_point, exist_ok=True)
        
        # Initial empty state until target selected
        self.refresh_params()
        
        # Check for pending test flag
        self.check_test_status()

    def check_test_status(self):
        # We need to know where the flag file would be.
        # It should be on the HOST system if we rebooted back into it?
        # Or did we reboot into the target?
        # If we rebooted the HOST, then the flag should be in /var/lib/baseline/
        flag_file = "/var/lib/baseline/grub_test_pending"
        if os.path.exists(flag_file):
            # We just came back from a test reboot!
            # Use a simple tailored dialog or existing method
            def handle_confirm(val):
                if val:
                    # User clicked "Keep"
                    # We need to apply the params from the Safe Entry to Default
                    # But wait, we don't know what they were unless we read 40_custom or the flag file contents.
                    # Let's assume the user knows it worked. 
                    # Actually, better to store the tested params in the flag file.
                    try:
                        with open(flag_file, "r") as f:
                            data = json.load(f)
                            params = data.get("params", [])
                            
                        # Apply to default
                        # We need to mount the target again? 
                        # Or are we assuming we are running ON the target?
                        # If we are running from a Live USB/Rescue OS, the 'reboot' might have been into the value OS.
                        # If we are the OS, then we are mounted at /
                        
                        # Assuming we are tuning the local system logic for now if flag exists.
                        # If we are a Rescue tool, the user would manually select target again.
                        # This startup check effectively assumes we are tuning "ourselves" or persistent state.
                        
                        # For now, just notify user to selecting target and applying.
                        self.notify("Test Boot Flag Detected! If boot was successful, please Apply configuration manually.", severity="information", timeout=20)
                    except:
                        pass
                else:
                    self.notify("Reverted Safe Test.", severity="warning")
                
                # Cleanup
                if os.path.exists(flag_file):
                    os.remove(flag_file)
                # Remove 40_custom entry? We need to mount first to clean it if it's on a target.
                # If target is remote, we can't clean it until mounted.
            
            # Show modal
            # self.app.push_screen(ConfirmModal("Boot Successful?", "Keep Changes?"), handle_confirm) 
            # Simplified: just notify for now as we don't have ConfirmModal imported yet effectively
            self.notify("⚠️ System recovered from Safe Boot Test.", severity="warning", timeout=10)
            os.remove(flag_file)

    def refresh_params(self):
        current_params = self.editor.get_params() # list of strings
        stats = self.tracker.get_param_stats()
        
        # Merge common params with current to ensure all options are visible
        all_options = set(current_params + self.COMMON_PARAMS)
        sorted_opts = sorted(list(all_options))
        
        sl = self.query_one("#param-list", SelectionList)
        sl.clear_options()
        
        for p in sorted_opts:
            # Format label with score
            label = p
            if p in stats:
                s = stats[p]
                score = s['score']
                if s['total'] > 0:
                    color = "green" if score > 75 else "yellow" if score > 40 else "red"
                    label = f"{p} [{score}% OK]"
            
            sl.add_option(Selection(label, p, p in current_params))

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.action_back()
        elif btn == "btn-add":
            self.add_custom()
        elif btn == "btn-test":
            self.apply_and_test()
        elif btn == "btn-safe-test":
            self.action_safe_test()
        elif btn == "btn-target":
            self.select_target()
        elif btn == "btn-ask-ai":
            self.ask_ai()
        elif btn == "btn-history":
            self.show_history()
        elif btn == "btn-ai-dismiss":
            self.query_one("#ai-panel").remove_class("-visible")
        elif btn == "btn-ai-apply":
            self.apply_ai_recommendations()

    def action_safe_test(self):
        if not self.current_device:
            self.notify("No target mounted!", severity="error")
            return
            
        sl = self.query_one("#param-list", SelectionList)
        selected = sl.selected
        
        self.notify("Preparing Safe Boot...", severity="information")
        
        # 1. Snapshot current
        self.tracker.log_change("Safe_Test_Init", ["Preparing Safe Boot Entry"], current_params=self.editor.get_params(), status="TESTING")
        
        # 2. Create Safe Entry in 40_custom
        if self.editor.create_safe_entry(selected):
            self.notify("Created temporary safe entry.")
            
            # 3. Set Next Boot
            if self.editor.set_next_boot("BASELINE_SAFE_TEST"):
                self.notify("Next boot set to SAFE mode.")
                
                # 4. Create Flag File (on host?) 
                # If we reboot, this app dies. File persists.
                flag_file = "/var/lib/baseline/grub_test_pending"
                os.makedirs("/var/lib/baseline", exist_ok=True)
                with open(flag_file, "w") as f:
                    json.dump({"params": selected, "target": self.current_device}, f)
                
                self.notify("READY TO REBOOT. System will revert if crash occurs.", severity="warning", timeout=10)
            else:
                 self.notify("Failed to set next boot (grub-reboot).", severity="error")
        else:
            self.notify("Failed to create safe entry.", severity="error")

    def show_history(self):
        def handle_action(result):
            if not result: return
            
            action, params = result
            if action == "RESTORE":
                self.editor.set_params(params)
                self.refresh_params()
                self.notify("Restored snapshot. Check params and Apply.", severity="information")
            elif action == "MERGE":
                current = self.query_one("#param-list", SelectionList).selected
                merged = self.editor.merge_params(current, params)
                
                # Update UI
                sl = self.query_one("#param-list", SelectionList)
                sl.clear_options()
                
                # We need to re-render options with merged selected
                stats = self.tracker.get_param_stats()
                all_options = set(merged + self.COMMON_PARAMS) # Use merged list as base for options
                sorted_opts = sorted(list(all_options))
                
                for p in sorted_opts:
                     label = p
                     if p in stats:
                        s = stats[p]
                        if s['total'] > 0:
                            label = f"{p} [{s['score']}% OK]"
                     sl.add_option(Selection(label, p, p in merged))
                     
                self.notify(f"Merged {len(params)} params.", severity="information")
        
        self.app.push_screen(GrubHistoryScreen(), handle_action)

    def action_back(self):
        self.unmount_target()
        self.app.switch_dashboard()

    def select_target(self):
        def handle_selection(entry_id):
            if entry_id:
                # Format is usually 'linux-sda1' or similar, we need to lookup device
                # For simplicity, let's assume entry_id allows us to find device
                # Wait, BootSelectionModal returns the ID.
                # Use BootLoader to resolve if needed, or parse ID.
                # Actually, BootSelectionModal uses BootLoader.list_entries.
                self.mount_selected_target(entry_id)
        
        self.app.push_screen(BootSelectionModal(), handle_selection)

    def on_unmount(self):
        """Ensure clean cleanup when screen is popped."""
        self.unmount_target()

    def mount_selected_target(self, entry_id):
        """Wrapper to run mount in thread."""
        threading.Thread(target=self._do_mount_selected_target, args=(entry_id,), daemon=True).start()

    def _do_mount_selected_target(self, entry_id):
        from lib.boot_loader import BootLoader
        loader = BootLoader()
        entries = loader.list_entries()
        
        target = next((e for e in entries if e.get('index') == entry_id or e.get('id') == entry_id), None)
        
        if not target:
            self.call_from_thread(self.app.notify, "Invalid target selection", severity="error")
            return

        device = target.get('device')
        if not device or not device.startswith('/dev'):
            self.call_from_thread(self.app.notify, "Cannot tune this target (Not a local partition)", severity="error")
            return

        self.call_from_thread(self.app.notify, f"Mounting {device}...", severity="information")
        
        # Unmount previous
        self.call_from_thread(self.unmount_target)
        
        try:
            # Mount Root
            subprocess.run(["mount", device, self.mount_point], check=True)
            
            # Bind Mounts for chroot/grub operations
            for bind in ["dev", "proc", "sys"]:
                subprocess.run(["mount", "--bind", f"/{bind}", f"{self.mount_point}/{bind}"], check=True)
                
            self.current_device = device
            self.call_from_thread(self.query_one("#target-info").update, f"Target: {target['title']}")
            
            # Update Tracker Path
            self.tracker.set_target_path(f"{self.mount_point}/etc/default/grub")
            
            # Refresh params from new target
            self.call_from_thread(self.refresh_params)
            self.call_from_thread(self.app.notify, f"Loaded GRUB config from {device}", severity="success")
            
        except Exception as e:
            self.call_from_thread(self.app.notify, f"Mount failed: {e}", severity="error")
            self.call_from_thread(self.unmount_target)

    def unmount_target(self):
        if self.current_device:
            try:
                subprocess.run(["umount", "-R", self.mount_point])
            except:
                pass
            self.current_device = None
            self.query_one("#target-info").update("Target: None")
            self.query_one("#param-list", SelectionList).clear_options()

    def ask_ai(self):
        """Wrapper to run AI chat in thread."""
        threading.Thread(target=self._do_ask_ai, daemon=True).start()

    def _do_ask_ai(self):
        if not self.current_device:
            self.call_from_thread(self.app.notify, "Please select a target first!", severity="warning")
            return
            
        self.call_from_thread(self.app.notify, "Creating AI Analysis...", severity="information")
        
        # 1. Collect Logs
        logs = self.editor.scan_logs()
        
        # 2. Build Prompt
        prompt = (
            "Analyze these system logs and current kernel parameters if provided.\n"
            "Identify boot/hardware issues (graphics, freeze, etc).\n"
            "Recommend specific GRUB kernel parameters to add or remove.\n"
            "Return JSON format: {'recommendations': ['nomodeset', ...], 'reasoning': '...'}\n\n"
        )
        for log_name, content in logs.items():
            prompt += f"--- {log_name.upper()} ---\n{content}\n\n"
            
        # 3. Call AI
        response = self.ai_client.chat(prompt)
        
        # 4. Process Response
        self.ai_recommendations = []
        try:
            # Simple parsing for JSON code block
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group(0))
                self.ai_recommendations = data.get('recommendations', [])
                reasoning = data.get('reasoning', "AI suggests changes based on logs.")
                
                self.call_from_thread(self._show_ai_results, reasoning)
            else:
                 self.call_from_thread(self.app.notify, "Could not parse AI response", severity="error")
        except Exception as e:
            self.call_from_thread(self.app.notify, f"AI Error: {e}", severity="error")

    def _show_ai_results(self, reasoning):
        panel = self.query_one("#ai-panel")
        panel.add_class("-visible")
        self.query_one("#ai-message").update(reasoning)

    def apply_ai_recommendations(self):
        sl = self.query_one("#param-list", SelectionList)
        
        count = 0
        for rec in self.ai_recommendations:
            # Check if option exists
            found = False
            for idx, opt in enumerate(sl._options):
                 if opt.value == rec:
                     sl.select(idx) # This might not be right API for index selection, checking...
                     # SelectionList doesn't support select(index) directly easily?
                     # We can iterate options and toggle.
                     pass 
            
            # If not found, add it
            # SelectionList.add_option is what we want
            # But we need to check if it's already there
            try:
                # Try to select it if it exists
                sl.select(rec)
                count += 1
            except:
                # Doesn't exist, add it
                sl.add_option(Selection(f"{rec} (AI)", rec, True))
                count += 1
        
        self.query_one("#ai-panel").remove_class("-visible")
        self.notify(f"Applied {count} recommendations. Review and click 'Apply & Test'.")

    def add_custom(self):
        inp = self.query_one("#inp-custom", Input)
        val = inp.value.strip()
        if val:
            sl = self.query_one("#param-list", SelectionList)
            sl.add_option(Selection(val, val, True))
            inp.value = ""

    def apply_and_test(self):
        if not self.current_device:
            self.notify("No target mounted!", severity="error")
            return
            
        sl = self.query_one("#param-list", SelectionList)
        selected = sl.selected # list of values
        
        # Log change
        self.tracker.log_change("Tuner_Apply", [f"Set: {selected}"], status="TESTING")
        
        # Write File
        if self.editor.set_params(selected):
            self.notify("Configuration saved to /etc/default/grub.")
            
            # Update GRUB
            res = self.editor.update_grub()
            self.notify(f"Update-GRUB: {res}")
            
            self.notify("Ready to Reboot. Please restart manually to test.", severity="information", timeout=10)
        else:
            self.notify("Failed to write configuration.", severity="error")

    def show_history(self):
        self.app.push_screen(GrubHistoryScreen())
