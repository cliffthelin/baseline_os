from textual.app import ComposeResult
from textual.widgets import Label, Button, Static, Log, DataTable
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from lib.lvm import activate_lvm
import subprocess
import os

class LvmToolsScreen(Vertical):
    """
    Interface for LVM2 management (pvs, vgs, lvs).
    """

    CSS = """
    LvmToolsScreen {
        background: $background;
    }
    
    .panel-box {
        padding: 1;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface;
        height: auto;
    }
    
    .panel-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    DataTable {
        height: auto;
        max-height: 10;
        border: solid $primary-background;
    }
    
    #log-view {
        height: 8;
        border: solid $primary-background;
        background: $background;
        overflow-y: scroll;
    }
    
    .action-row {
        height: 3;
        margin-top: 1;
    }
    
    Button {
        margin-right: 1;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("📦 LVM2 MANAGEMENT (lvm2)", classes="header-title")
        
        with ScrollableContainer():
            # Physical Volumes
            with Vertical(classes="panel-box"):
                yield Label("Physical Volumes (pvs)", classes="panel-title")
                yield DataTable(id="tbl-pvs")

            # Volume Groups
            with Vertical(classes="panel-box"):
                yield Label("Volume Groups (vgs)", classes="panel-title")
                yield DataTable(id="tbl-vgs")

            # Logical Volumes
            with Vertical(classes="panel-box"):
                yield Label("Logical Volumes (lvs)", classes="panel-title")
                yield DataTable(id="tbl-lvs")

            # Tool Log
            yield Label("Operation Log:", classes="label")
            yield Log(id="log-view", highlight=True)
            
            with Horizontal(classes="action-row"):
                yield Button("Scan & Activate (vgchange -ay)", id="btn-activate", variant="success")
                yield Button("Refresh Status", id="btn-refresh", variant="primary")
        
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.init_tables()
        self.refresh_all()

    def init_tables(self):
        # PVS
        pvs = self.query_one("#tbl-pvs", DataTable)
        pvs.add_columns("PV", "VG", "Fmt", "Attr", "PSize", "PFree")
        
        # VGS
        vgs = self.query_one("#tbl-vgs", DataTable)
        vgs.add_columns("VG", "#PV", "#LV", "#SN", "Attr", "VSize", "VFree")
        
        # LVS
        lvs = self.query_one("#tbl-lvs", DataTable)
        lvs.add_columns("LV", "VG", "Attr", "LSize", "Pool", "Origin")

    def refresh_all(self):
        self.refresh_pvs()
        self.refresh_vgs()
        self.refresh_lvs()

    def refresh_pvs(self):
        table = self.query_one("#tbl-pvs", DataTable)
        table.clear()
        
        if os.environ.get("BASELINE_MOCK"):
            table.add_row("/dev/sda2", "vg_system", "lvm2", "a--", "476.4g", "0")
            return

        try:
            res = subprocess.run(["pvs", "--noheadings", "--units", "g"], capture_output=True, text=True)
            for line in res.stdout.strip().splitlines():
                table.add_row(*line.split())
        except:
            pass

    def refresh_vgs(self):
        table = self.query_one("#tbl-vgs", DataTable)
        table.clear()
        
        if os.environ.get("BASELINE_MOCK"):
            table.add_row("vg_system", "1", "2", "0", "wzn--n", "476.4g", "0")
            return

        try:
            res = subprocess.run(["vgs", "--noheadings", "--units", "g"], capture_output=True, text=True)
            for line in res.stdout.strip().splitlines():
                table.add_row(*line.split())
        except:
            pass

    def refresh_lvs(self):
        table = self.query_one("#tbl-lvs", DataTable)
        table.clear()
        
        if os.environ.get("BASELINE_MOCK"):
            table.add_row("root", "vg_system", "-wi-ao----", "100.0g", "", "")
            table.add_row("home", "vg_system", "-wi-ao----", "376.4g", "", "")
            return

        try:
            res = subprocess.run(["lvs", "--noheadings", "--units", "g"], capture_output=True, text=True)
            for line in res.stdout.strip().splitlines():
                table.add_row(*line.split())
        except:
            pass

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.app.action_nav_imaging()
        elif btn == "btn-refresh":
            self.refresh_all()
            self.notify("Status refreshed.")
        elif btn == "btn-activate":
            self.run_activate()

    def run_activate(self):
        self.append_log("--- Scanning & Activating LVM ---")
        
        success, msg = activate_lvm()
        self.append_log(msg)
        if success:
            self.notify("LVM Activated successfully", severity="success")
            self.refresh_all()
        else:
            self.notify("Activation failed or no VGs found", severity="warning")
