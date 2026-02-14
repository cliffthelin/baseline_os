from textual.app import ComposeResult
from textual.widgets import Label, Button, Header, Footer, ListView, ListItem, Static, Log, Input
from textual.containers import Container, Vertical, Horizontal, Grid
from textual.screen import Screen, ModalScreen
import os
import subprocess
import re

class EfiManagerScreen(Screen):
    """
    Interface for efibootmgr.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
        ("r", "refresh", "Refresh List"),
    ]

    CSS = """
    EfiManagerScreen {
        background: $background;
    }
    
    .panel-box {
        padding: 1;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface;
    }
    
    #entry-list {
        height: 1fr;
        border: solid $primary-background;
        background: $background;
        margin-bottom: 1;
    }
    
    .action-row {
        height: auto;
        padding: 1 0;
    }
    
    Button {
        margin-right: 1;
    }
    
    .active-entry { color: $success; }
    .inactive-entry { color: $text-muted; }
    
    #log-view {
        height: 10;
        border: solid $primary-background;
        background: $background;
        overflow-y: scroll;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🔌 EFI BOOT MANAGER (efibootmgr)", classes="header-title")
        
        with Vertical(classes="panel-box", id="main-panel"):
            yield Label("Boot Entries (Order Preserved)", classes="panel-title")
            yield ListView(id="entry-list")
            
            with Horizontal(classes="action-row"):
                yield Button("Move Up", id="btn-up", disabled=True)
                yield Button("Move Down", id="btn-down", disabled=True)
                yield Button("Set Next Boot", id="btn-next", variant="primary", disabled=True)
            
            with Horizontal(classes="action-row"):
                yield Button("Toggle Active", id="btn-toggle", variant="warning", disabled=True)
                yield Button("Delete Entry", id="btn-delete", variant="error", disabled=True)

        yield Label("Operation Log:", classes="label")
        yield Log(id="log-view", highlight=True)
        
        with Horizontal(classes="action-bar"):
             yield Button("Back", id="btn-back")

    def on_mount(self):
        self.boot_order = [] # List of IDs ["0001", "0002"]
        self.entries = {}    # Dict { "0001": { "label": "Ubuntu", "active": True } }
        self.refresh_list()

    def refresh_list(self):
        self.entries = {}
        self.boot_order = []
        
        output = ""
        if os.environ.get("BASELINE_MOCK"):
            output = """Before Output...
BootCurrent: 0001
Timeout: 0 seconds
BootOrder: 0001,0002,0003
Boot0001* Ubuntu
Boot0002* Windows Boot Manager
Boot0003  USB Drive"""
        else:
            try:
                output = subprocess.check_output(["efibootmgr"], text=True)
            except Exception as e:
                self.append_log(f"Error running efibootmgr: {e}")
                return

        # Parse Output
        order_line = None
        for line in output.splitlines():
            if line.startswith("BootOrder:"):
                order_line = line.split(":", 1)[1].strip()
            elif line.startswith("Boot"):
                # Boot0001* Label
                m = re.match(r"Boot([0-9A-F]+)(\*?)\s+(.*)", line)
                if m:
                    eid = m.group(1)
                    active = (m.group(2) == "*")
                    label = m.group(3)
                    self.entries[eid] = { "label": label, "active": active }
        
        if order_line:
            self.boot_order = order_line.split(",")
        else:
            # If no order line, just list available entries sorted
            self.boot_order = sorted(self.entries.keys())

        # Populate ListView
        lv = self.query_one("#entry-list", ListView)
        lv.clear()
        
        for eid in self.boot_order:
            if eid in self.entries:
                data = self.entries[eid]
                icon = "✅" if data['active'] else "❌"
                text = f"[{eid}] {icon} {data['label']}"
                item = ListItem(Label(text), id=f"entry-{eid}")
                if not data['active']:
                    item.add_class("inactive-entry")
                else:
                    item.add_class("active-entry")
                lv.append(item)
                
        # Also list entries NOT in boot order (orphans)
        for eid in self.entries:
            if eid not in self.boot_order:
                data = self.entries[eid]
                text = f"[{eid}] ? {data['label']} (Not in Order)"
                item = ListItem(Label(text), id=f"entry-{eid}")
                lv.append(item)

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_list_view_selected(self, event: ListView.Selected):
        self.selected_id = event.item.id.replace("entry-", "")
        self.query_one("#btn-up").disabled = False
        self.query_one("#btn-down").disabled = False
        self.query_one("#btn-next").disabled = False
        self.query_one("#btn-toggle").disabled = False
        self.query_one("#btn-delete").disabled = False

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.dismiss()
        elif btn == "btn-up":
            self.move_entry(-1)
        elif btn == "btn-down":
            self.move_entry(1)
        elif btn == "btn-toggle":
            self.toggle_active()
        elif btn == "btn-next":
            self.set_next()
        elif btn == "btn-delete":
            self.delete_entry()

    def move_entry(self, direction):
        if not hasattr(self, 'selected_id'): return
        
        try:
            current_idx = self.boot_order.index(self.selected_id)
            new_idx = current_idx + direction
            
            if 0 <= new_idx < len(self.boot_order):
                # Swap
                self.boot_order[current_idx], self.boot_order[new_idx] = self.boot_order[new_idx], self.boot_order[current_idx]
                
                # Apply change: efibootmgr -o 0001,0002...
                new_order_str = ",".join(self.boot_order)
                self.run_efibootmgr(["-o", new_order_str], f"Set Order: {new_order_str}")
                self.refresh_list()
        except ValueError:
            pass

    def toggle_active(self):
        if not hasattr(self, 'selected_id'): return
        data = self.entries.get(self.selected_id)
        if not data: return
        
        # If currently active (*), we want to deactivate (-A). Else activate (-a).
        flag = "-A" if data['active'] else "-a"
        action = "Deactivate" if data['active'] else "Activate"
        
        self.run_efibootmgr(["-b", self.selected_id, flag], f"{action} {self.selected_id}")
        self.refresh_list()

    def set_next(self):
        if not hasattr(self, 'selected_id'): return
        self.run_efibootmgr(["-n", self.selected_id], f"Set Next Boot: {self.selected_id}")

    def delete_entry(self):
        if not hasattr(self, 'selected_id'): return
        # efibootmgr -b XXXX -B
        self.run_efibootmgr(["-b", self.selected_id, "-B"], f"Deleted Entry {self.selected_id}")
        self.refresh_list()

    def run_efibootmgr(self, args, desc):
        self.append_log(f"--- {desc} ---")
        cmd = ["efibootmgr"] + args
        self.append_log(f"Command: {' '.join(cmd)}")
        
        if os.environ.get("BASELINE_MOCK"):
            self.append_log("Mock: Success.")
            self.notify("Success (Mock)", severity="success")
            return

        try:
            res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            if res.returncode == 0:
                self.notify("Success", severity="success")
            else:
                self.append_log(res.stdout)
                self.notify("Failed", severity="error")
        except Exception as e:
            self.append_log(f"Error: {e}")
