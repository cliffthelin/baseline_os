from textual.app import ComposeResult
from textual.widgets import Label, Button, DataTable, Header, Footer, Static, ListItem, ListView
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen, ModalScreen
from ui.icons import Icons
from lib.grub_tracker import GrubTracker

class GrubHistoryScreen(Screen):
    """
    Time Machine for GRUB Configurations.
    Allows viewing past configs, diffs, and restoring state.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
    ]

    CSS = """
    GrubHistoryScreen {
        background: $background;
    }
    
    .history-layout {
        height: 1fr;
        grid-size: 2;
        grid-gutter: 1;
        padding: 1;
    }
    
    #history-list {
        height: 1fr;
        border: solid $secondary;
        background: $surface;
    }
    
    #detail-panel {
        height: 1fr;
        border: solid $secondary;
        background: $surface;
        padding: 1;
    }
    
    .status-good { color: $success; }
    .status-bad { color: $error; }
    .status-test { color: $warning; }
    
    .detail-header {
        text-style: bold;
        border-bottom: solid $primary;
        margin-bottom: 1;
    }
    
    #diff-view {
        height: 1fr;
        border: solid $primary-background;
        background: $background;
        color: $text;
        overflow-y: scroll;
    }
    
    .action-bar {
        height: auto;
        padding: 1;
        border-top: solid $primary-background;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("📜 GRUB CONFIGURATION HISTORY", classes="header-title")
        
        with Horizontal(classes="history-layout"):
            # Left: List of entries
            with Vertical():
                yield Label("Past Configurations", classes="section-title")
                yield ListView(id="history-list")
            
            # Right: Details
            with Vertical(id="detail-panel"):
                yield Label("Selected Entry Details", classes="detail-header")
                yield Label("Select an entry to view details.", id="lbl-info")
                yield Static(id="diff-view")
                
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")
            yield Button("Restore (Overwrite)", id="btn-restore", variant="error", disabled=True)
            yield Button("Merge (Add)", id="btn-merge", variant="warning", disabled=True)
            yield Button("Mark as SUCCESS", id="btn-good", variant="success", disabled=True)
            yield Button("Mark as FAILED", id="btn-bad", variant="primary", disabled=True)

    def on_mount(self):
        self.tracker = GrubTracker()
        self.refresh_list()
        
    def refresh_list(self):
        history = self.tracker.get_structured_history()
        lv = self.query_one("#history-list", ListView)
        lv.clear()
        
        if not history:
            lv.append(ListItem(Label("No history available yet.", classes="status-test"), id="hist-empty"))
            return
        
        for idx, entry in enumerate(history):
            ts = entry['timestamp']
            status = entry.get('status', 'TESTING')
            action = entry.get('action', 'Unknown')
            
            from ui.icons import Icons
            icon = Icons.HELP
            s_class = "status-test"
            if status == "SUCCESSFUL": 
                icon = Icons.SUCCESS
                s_class = "status-good"
            elif status == "FAILED": 
                icon = Icons.FAILURE
                s_class = "status-bad"
            
            label = f"{icon} {ts} - {action}"
            item = ListItem(Label(label, classes=s_class), id=f"hist-{idx}")
            lv.append(item)

    def on_list_view_selected(self, event: ListView.Selected):
        idx = int(event.item.id.split("-")[1])
        self.selected_entry = self.tracker.get_structured_history()[idx]
        self.update_details(self.selected_entry)

    def update_details(self, entry):
        info_lbl = self.query_one("#lbl-info")
        diff_view = self.query_one("#diff-view")
        
        params = ", ".join(entry.get('params', [])) or "No param data recorded."
        
        info_text = f"Timestamp: {entry['timestamp']}\nStatus: {entry.get('status')}\nParams: {params}"
        info_lbl.update(info_text)
        
        # Enable buttons
        self.query_one("#btn-restore").disabled = False
        self.query_one("#btn-merge").disabled = False
        self.query_one("#btn-good").disabled = False
        self.query_one("#btn-bad").disabled = False
        
        changes = "\n".join(entry.get('changes', []))
        diff_view.update(f"Changes Log:\n{changes}")

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.dismiss(None)
        elif btn == "btn-good":
            if hasattr(self, 'selected_entry'):
                self.tracker.mark_as_good(self.selected_entry['timestamp'], True)
                self.notify("Marked as SUCCESSFUL")
                self.refresh_list()
        elif btn == "btn-bad":
            if hasattr(self, 'selected_entry'):
                self.tracker.mark_as_good(self.selected_entry['timestamp'], False)
                self.notify("Marked as FAILED")
                self.refresh_list()
        elif btn == "btn-restore":
            if hasattr(self, 'selected_entry'):
                params = self.selected_entry.get('params', [])
                if params:
                    self.dismiss(("RESTORE", params))
                else:
                    self.notify("No parameter data in this entry.", severity="error")
        elif btn == "btn-merge":
             if hasattr(self, 'selected_entry'):
                params = self.selected_entry.get('params', [])
                if params:
                    self.dismiss(("MERGE", params))
                else:
                    self.notify("No parameter data in this entry.", severity="error")
