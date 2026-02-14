from textual.app import ComposeResult
from textual.screen import Screen
from textual.widgets import Label, Button, Checkbox, RichLog, Static
from textual.containers import Vertical, Horizontal, Container
from lib.hydration import get_hydration_manager
import threading

class HydrationScreen(Screen):
    BINDINGS = [("escape", "back", "Back")]

    def __init__(self):
        super().__init__()
        self.mgr = get_hydration_manager()
        self.selected_groups = set()

    CSS = """
    HydrationScreen {
        layers: base;
        background: $background 80%;
    }
    
    #hydration-dialog {
        width: 80%;
        height: 90%;
        border: thick $primary;
        background: $surface;
        padding: 1 2;
        align: center middle;
    }
    
    .hydration-title {
        text-align: center;
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }
    
    .group-container {
        border: solid $surface-lighten-1;
        padding: 1;
        margin: 1 0;
        height: auto;
    }
    
    .group-desc {
        color: $text-muted;
        margin-left: 4;
    }
    
    #hydration-log {
        height: 1fr;
        background: $background;
        border: solid $primary-background;
        margin-top: 1;
    }
    
    .status-hydrated {
        color: $success;
        text-style: bold;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical(id="hydration-dialog"):
            yield Label("🌊 SYSTEM HYDRATION CENTER", classes="hydration-title")
            yield Label("Select package groups to install into your persistent vault.", classes="dim-label")
            
            with Vertical(id="groups-list"):
                for gid, group in self.mgr.groups.items():
                    is_done = self.mgr.get_status(gid)
                    status_str = " (Hydrated ✅)" if is_done else ""
                    with Container(classes="group-container"):
                        cb = Checkbox(f"{group.name}{status_str}", id=f"cb-{gid}", value=False)
                        if is_done:
                            cb.disabled = True
                        yield cb
                        yield Label(f"   {group.description} [Est: {group.size_est}]", classes="group-desc")
            
            yield Button("💧 Start Hydration", variant="success", id="btn-start-hydration")
            yield RichLog(id="hydration-log", markup=True, wrap=True)
            yield Button("Back", variant="error", id="btn-back")

    def on_checkbox_changed(self, event: Checkbox.Changed):
        gid = event.checkbox.id.replace("cb-", "")
        if event.value:
            self.selected_groups.add(gid)
        else:
            self.selected_groups.remove(gid)

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-start-hydration":
            if not self.selected_groups:
                self.notify("Please select at least one group.", severity="warning")
                return
            self.start_hydration_workflow()
        elif event.button.id == "btn-back":
            self.dismiss()

    def start_hydration_workflow(self):
        log = self.query_one("#hydration-log", RichLog)
        log.clear()
        log.write("[bold cyan]Initiating System Hydration Sequence...[/]")
        
        btn = self.query_one("#btn-start-hydration", Button)
        btn.disabled = True
        
        threading.Thread(target=self._hydration_worker, daemon=True).start()

    def _hydration_worker(self):
        log_widget = self.query_one("#hydration-log", RichLog)
        
        def log(msg):
            self.app.call_from_thread(log_widget.write, msg)

        for gid in self.selected_groups:
            log(f"\n[bold yellow]Toggling tier: {gid}...[/]")
            success = self.mgr.hydrate(gid, log)
            if not success:
                log(f"[bold red]Hydration failed for {gid}. Stopping sequence.[/]")
                break
        
        log("\n[bold green]Hydration workflow finished.[/]")
        self.app.call_from_thread(self._finish_ui)

    def _finish_ui(self):
        self.query_one("#btn-start-hydration", Button).disabled = False
        self.notify("Hydration task completed.", severity="success")
        # Refresh checkboxes (simplified)
        for gid in self.mgr.groups:
            cb = self.query_one(f"#cb-{gid}", Checkbox)
            if self.mgr.get_status(gid):
                cb.label = f"{self.mgr.groups[gid].name} (Hydrated ✅)"
                cb.disabled = True
                cb.value = False
