from textual.app import ComposeResult
from textual.widgets import Label, Button, Header, Footer, ListView, ListItem, Static, Log, Input
from textual.containers import Container, Vertical, Horizontal, Grid
from textual.screen import Screen, ModalScreen
import os
import subprocess
import re
import json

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
    
    #split-container {
        height: 1fr;
        margin-bottom: 1;
    }

    #left-pane {
        width: 1fr;
        height: 100%;
        margin-right: 2;
    }

    #right-pane {
        width: 1fr;
        height: 100%;
    }

    #entry-list {
        height: 1fr;
        border: solid $primary-background;
        background: $background;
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
        height: 6;
        border: solid $primary-background;
        background: $background;
        overflow-y: scroll;
    }
    
    #details-panel {
        height: 1fr;
        border: solid $secondary;
        background: $surface;
        padding: 0 1;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🔌 EFI BOOT MANAGER (efibootmgr)", classes="header-title")
        
        with Vertical(classes="panel-box", id="main-panel"):
            with Horizontal(id="split-container"):
                # Left Side: List
                with Vertical(id="left-pane"):
                    yield Label("Boot Entries (Order Preserved)", classes="panel-title")
                    yield ListView(id="entry-list")
                
                # Right Side: Details
                with Vertical(id="right-pane"):
                    yield Label("Selected Entry Details:", classes="panel-title")
                    yield Static("Select an entry to view details...", id="details-panel")
            
            # Actions (Full Width Below)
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
        self.boot_order = [] 
        self.entries = {}    
        self._disk_map = self._build_disk_map()
        self.refresh_list()

    def _build_disk_map(self):
        """Map of PARTUUID -> {name, model, size, label, fstype}"""
        mapping = {}
        try:
            cmd = ["lsblk", "-J", "-o", "NAME,PATH,PARTUUID,MODEL,SIZE,FSTYPE,LABEL,TYPE"]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode == 0:
                data = json.loads(res.stdout)
                for dev in data.get("blockdevices", []):
                    self._recurse_blk(dev, mapping)
        except Exception:
            pass
        return mapping

    def _recurse_blk(self, node, mapping):
        # Store by PARTUUID
        if node.get("partuuid"):
            mapping[node["partuuid"].lower()] = node
        
        # Also store by PATH for backup
        mapping[node.get("path", "")] = node
        
        if "children" in node:
            for child in node["children"]:
                self._recurse_blk(child, mapping)

    def refresh_list(self):
        self.entries = {}
        self.boot_order = []
        
        output = ""
        if os.environ.get("BASELINE_MOCK"):
             # Mock with verbose paths
             output = """BootCurrent: 0001
Timeout: 0 seconds
BootOrder: 0001,0002
Boot0001* Ubuntu	HD(1,GPT,3dc8d262-9ef5-48ec-bddc-6484bb80e3c0,0x800,0x219800)/File(\\EFI\\ubuntu\\shimx64.efi)
Boot0002* Windows Boot Manager	HD(1,GPT,d6a8837d-cb60-4027-a165-111a94f4acaa,0x800,0x32000)/File(\\EFI\\Microsoft\\Boot\\bootmgfw.efi)"""
        else:
            try:
                # Use -v to ensure we get paths
                output = subprocess.check_output(["efibootmgr", "-v"], text=True)
            except Exception as e:
                self.append_log(f"Error running efibootmgr: {e}")
                return

        # Parse Output
        order_line = None
        for line in output.splitlines():
            if line.startswith("BootOrder:"):
                order_line = line.split(":", 1)[1].strip()
            elif line.startswith("Boot"):
                # Boot0001* Label   HD(...)
                m = re.match(r"Boot([0-9A-F]+)(\*?)\s+(.*)", line)
                if m:
                    eid = m.group(1)
                    active = (m.group(2) == "*")
                    raw_content = m.group(3)
                    
                    # Split Name vs Path (Tab or HD/File pattern)
                    # Often "Label\tHD(...)"
                    if "\t" in raw_content:
                        parts = raw_content.split("\t", 1)
                        name = parts[0].strip()
                        path = parts[1].strip()
                    elif "   " in raw_content:
                        parts = raw_content.split("   ", 1)
                        name = parts[0].strip()
                        path = parts[1].strip()
                    else:
                        # Fallback: look for HD( or File(
                        match_path = re.search(r"(HD\(|File\(|PciRoot\().*", raw_content)
                        if match_path:
                            idx = match_path.start()
                            name = raw_content[:idx].strip()
                            path = raw_content[idx:].strip()
                        else:
                            name = raw_content
                            path = ""
                            
                    self.entries[eid] = { "label": name, "path": path, "active": active, "raw": line }
        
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
    
    def on_list_view_highlighted(self, event: ListView.Highlighted):
        """Update detail panel on selection change."""
        if not event.item: return
        eid = event.item.id.replace("entry-", "")
        self._update_details(eid)
        
    def _update_details(self, eid):
        """Show full path and resolved disk info."""
        data = self.entries.get(eid)
        if not data: return
        
        detail_txt = f"[bold]Label:[/bold] {data['label']}\n"
        detail_txt += f"[bold]Status:[/bold] {'Active' if data['active'] else 'Inactive'}\n"
        
        # Raw Path
        path = data.get('path', '')
        detail_txt += f"[bold]Raw Path:[/bold] {path}\n"
        
        # Resolve PARTUUID
        # HD(1,GPT,3dc8d262-...,...)
        if "GPT," in path or "MBR," in path:
            try:
                # Extract UUID. It's usually the 3rd token in CSV inside parens
                # HD(PartNum, Type, UUID, Start, Size)
                inner = path.split("(", 1)[1].split(")")[0]
                tokens = inner.split(",")
                if len(tokens) >= 3:
                    uuid = tokens[2].lower()
                    
                    # Look up
                    disk = self._disk_map.get(uuid)
                    if disk:
                        friendly = f"{disk.get('name')} ({disk.get('size')})"
                        model = disk.get('model', '')
                        if not model:
                            # Try to find parent for model
                             # (Simplification: just show what we have)
                             pass
                        
                        detail_txt += "\n[bold green]✅ Resolved Partition:[/]\n"
                        detail_txt += f"  • Name: {friendly}\n"
                        detail_txt += f"  • Model: {model}\n"
                        detail_txt += f"  • FS: {disk.get('fstype', 'Unknown')}\n"
                        detail_txt += f"  • Label: {disk.get('label', '-')}"
                    else:
                        detail_txt += "\n[yellow]⚠️ Could not resolve partition UUID on current system.[/]"
            except:
                pass
                
        self.query_one("#details-panel", Static).update(detail_txt)

    def on_list_view_selected(self, event: ListView.Selected):
        self.selected_id = event.item.id.replace("entry-", "")
        self._update_details(self.selected_id)
        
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
