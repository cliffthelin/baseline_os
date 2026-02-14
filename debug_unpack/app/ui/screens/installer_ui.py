from textual.app import ComposeResult
from textual.widgets import Label, Button, ListView, ListItem, ProgressBar, Static
from textual.containers import Vertical, Horizontal, Container
from textual.screen import Screen, ModalScreen
from textual.worker import Worker, WorkerState
from lib.installer import Installer
import asyncio

class InstallerScreen(Screen):
    """
    Wizard for installing Baseline OS to a disk.
    """
    CSS = """
    InstallerScreen {
        layers: base overlay;
    }
    
    .wizard-step {
        height: 100%;
        align: center middle;
    }
    
    .hidden {
        display: none;
    }
    
    #target-list {
        height: 10;
        border: solid $primary;
        margin: 1 2;
    }
    
    .warning-box {
        background: $error-darken-2;
        color: $error-lighten-2;
        border: solid $error;
        padding: 1;
        margin: 1 2;
        text-align: center;
    }
    
    .progress-box {
        width: 60%;
        height: auto;
        border: solid $accent;
        padding: 2;
    }
    
    #status-log {
        height: 5;
        background: $surface-darken-1;
        color: $text-muted;
        border: solid $primary-background;
        margin-top: 1;
    }
    
    .nav-bar {
        dock: bottom;
        height: 3;
        padding: 0 1;
        background: $surface;
    }
    """

    def compose(self) -> ComposeResult:
        # STEP 1: SELECT TARGET
        with Vertical(id="step-1", classes="wizard-step"):
            yield Label("Select Installation Target", classes="section-title")
            yield Label("Select the drive to install Baseline OS onto:", classes="instruction")
            yield ListView(id="target-list")
            yield Label("Scanning for drives...", id="lbl-scan-status")
        
        # STEP 2: CONFIRM
        with Vertical(id="step-2", classes="wizard-step hidden"):
            yield Label("⚠️ WARNING: DATA DESTRUCTION", classes="section-title")
            with Container(classes="warning-box"):
                yield Label("This operation will COMPLETELY WIPE the selected drive!")
                yield Label("All data on the target device will be lost forever.", id="lbl-target-confirm")
            yield Label("Are you absolutely sure you want to proceed?")
            
        # STEP 3: INSTALLING
        with Vertical(id="step-3", classes="wizard-step hidden"):
            with Vertical(classes="progress-box"):
                yield Label("Installing Baseline OS...", id="lbl-progress-title")
                yield ProgressBar(total=100, id="install-progress", show_eta=True)
                yield Label("Initializing...", id="lbl-progress-detail")
            
        # STEP 4: SUCCESS
        with Vertical(id="step-4", classes="wizard-step hidden"):
            yield Label("✅ Installation Complete!", classes="section-title")
            yield Label("Baseline OS has been successfully installed.")
            yield Label("Remove the installation media and reboot.")
            
        # NAVIGATION
        with Horizontal(classes="nav-bar"):
            yield Button("Cancel", id="btn-cancel", variant="default")
            yield Button("Next", id="btn-next", variant="primary", classes="hidden")
            yield Button("Install Now", id="btn-commit", variant="error", classes="hidden")
            yield Button("Reboot", id="btn-reboot", variant="success", classes="hidden")

    def on_mount(self):
        self.current_step = 1
        self.selected_target = None
        self.installer = Installer()
        self.scan_drives()

    def scan_drives(self):
        list_view = self.query_one("#target-list")
        list_view.clear()
        
        targets = self.installer.list_install_targets()
        
        if not targets:
            self.query_one("#lbl-scan-status").update("No suitable drives found.")
            return

        self.query_one("#lbl-scan-status").update(f"Found {len(targets)} drives.")
        for t in targets:
            label = f"{t['model']} ({t['size']}) - {t['path']}"
            item = ListItem(Label(label), id=t['path'].replace("/", "_"))
            item.target_data = t
            list_view.append(item)

    def on_list_view_selected(self, event: ListView.Selected):
        self.selected_target = event.item.target_data
        self.query_one("#btn-next").remove_class("hidden")

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        
        if btn == "btn-cancel":
            self.app.pop_screen()
            
        elif btn == "btn-next":
            self.show_step(2)
            lbl = self.query_one("#lbl-target-confirm")
            lbl.update(f"Target: {self.selected_target['path']} ({self.selected_target['model']})")
            
        elif btn == "btn-commit":
            self.show_step(3)
            self.run_installation()
            
        elif btn == "btn-reboot":
            # In a real scenario, regular reboot
            # For now, just exit screen and notify
            self.app.pop_screen()
            self.app.run_native_tool(["reboot"], "Rebooting system...")

    def show_step(self, step_num):
        self.current_step = step_num
        
        # Hide all
        for i in range(1, 5):
            self.query_one(f"#step-{i}").add_class("hidden")
            
        # Show current
        self.query_one(f"#step-{step_num}").remove_class("hidden")
        
        # Button Logic
        self.query_one("#btn-cancel").display = (step_num < 3)
        self.query_one("#btn-next").display = False
        self.query_one("#btn-commit").display = False
        self.query_one("#btn-reboot").display = False

        if step_num == 1:
            self.query_one("#btn-next").display = (self.selected_target is not None)
            self.query_one("#btn-next").remove_class("hidden")
            
        elif step_num == 2:
            self.query_one("#btn-commit").display = True
            self.query_one("#btn-commit").remove_class("hidden")
            
        elif step_num == 4:
            self.query_one("#btn-reboot").display = True
            self.query_one("#btn-reboot").remove_class("hidden")
            
    def run_installation(self):
        worker = self.run_worker(self._install_task, exclusive=True, thread=True)

    def _install_task(self):
        bar = self.query_one("#install-progress")
        lbl = self.query_one("#lbl-progress-detail")
        
        def progress_cb(percent, msg):
            self.app.call_from_thread(bar.update, progress=percent)
            self.app.call_from_thread(lbl.update, msg)
            
        target = self.selected_target['path']
        
        # 1. Prepare
        self.app.call_from_thread(lbl.update, "Partitioning Disk...")
        if not self.installer.prepare_disk(target, progress_cb):
            self.app.call_from_thread(self.notify, "Disk preparation failed!", severity="error")
            self.app.call_from_thread(self.app.pop_screen)
            return

        # 2. Install System
        self.app.call_from_thread(lbl.update, "Copying Files...")
        self.app.call_from_thread(bar.update, progress=30)
        if not self.installer.install_system(target, "/", progress_cb):
             self.app.call_from_thread(self.notify, "File copy failed!", severity="error")
             self.app.call_from_thread(self.app.pop_screen)
             return

        # 3. Bootloader
        self.app.call_from_thread(lbl.update, "Installing Bootloader...")
        self.app.call_from_thread(bar.update, progress=80)
        if not self.installer.install_bootloader(target, progress_cb):
             self.app.call_from_thread(self.notify, "Bootloader install failed!", severity="error")
             self.app.call_from_thread(self.app.pop_screen)
             return
             
        self.app.call_from_thread(bar.update, progress=100)
        self.app.call_from_thread(self.show_step, 4)
