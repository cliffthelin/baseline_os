from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Static, DataTable, Log, Input, ContentSwitcher, TabbedContent, TabPane, Tree
from textual.containers import Container, Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from textual.binding import Binding
from lib.windows_surgery import WindowsSurgeryLib
import os

class WinSurgeryScreen(Screen):
    """
    Advanced Windows Surgery: Offline Registry and Log Analysis.
    """
    BINDINGS = [
        Binding("escape", "back", "Back"),
        Binding("r", "refresh", "Refresh"),
    ]

    CSS = """
    WinSurgeryScreen {
        background: $background;
    }
    
    .surgery-panel {
        padding: 1;
        border: solid $secondary;
        background: $surface;
        height: 1fr;
    }
    
    .log-entry-error { color: $error; }
    .log-entry-warn { color: $warning; }
    .log-entry-info { color: $accent; }
    
    #reg-tree {
        height: 1fr;
        border: solid $primary-background;
    }
    
    #val-table {
        height: 10;
        border: solid $primary-background;
        margin-top: 1;
    }
    
    .action-row {
        height: 3;
        margin-top: 1;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🔪 WINDOWS ADVANCED SURGERY", classes="header-title")
        
        with Vertical(classes="surgery-panel"):
            yield Label("1. Select Windows Partition", classes="label")
            yield Select([], id="sel-win-part", prompt="Detecting Windows...")
            
            with TabbedContent():
                with TabPane("Registry Editor", id="tab-registry"):
                    with Horizontal():
                        yield Tree("\\", id="reg-tree")
                        with Vertical():
                            yield DataTable(id="val-table")
                            with Horizontal(classes="action-row"):
                                yield Label("New Data:", classes="label")
                                yield Input(placeholder="0x00000001", id="input-reg-data")
                                yield Button("Update Value", id="btn-reg-update", variant="success", disabled=True)

                with TabPane("SFC/DISM Logs", id="tab-logs"):
                    yield Log(id="log-view", highlight=True)
                    with Horizontal(classes="action-row"):
                        yield Button("Scan CBS.log", id="btn-scan-cbs", variant="primary")
                        yield Button("Analyze Failures", id="btn-analyze-logs", variant="warning")

        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_partitions()

    def refresh_partitions(self):
        parts = WindowsSurgeryLib.find_windows_partitions()
        opts = [(f"{p['label']} ({p['device']})", p['mountpoint']) for p in parts]
        self.query_one("#sel-win-part", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.value != Select.BLANK:
            self.current_mount = event.value
            self.load_hives()

    def load_hives(self):
        hives = WindowsSurgeryLib.get_registry_hives(self.current_mount)
        tree = self.query_one("#reg-tree", Tree)
        tree.clear()
        root = tree.root
        for h in hives:
            name = os.path.basename(h)
            node = root.add(name, data={"path": h, "type": "hive"})
            node.allow_expand = True

    def on_tree_node_expanded(self, event: Tree.NodeExpanded):
        node = event.node
        if node.data.get("type") in ["hive", "key"]:
            # If already has children, don't re-add
            if node.children: return
            
            # Use chntpw/hivex to get keys
            hive_path = self._find_hive_path(node)
            rel_path = self._get_relative_key_path(node)
            
            keys = WindowsSurgeryLib.get_hive_keys(hive_path, rel_path)
            for k in keys:
                n = node.add(k, data={"type": "key"})
                n.allow_expand = True

    def on_tree_node_selected(self, event: Tree.NodeSelected):
        node = event.node
        if node.data.get("type") == "key":
            self.selected_node = node
            hive_path = self._find_hive_path(node)
            rel_path = self._get_relative_key_path(node)
            
            values = WindowsSurgeryLib.get_hive_values(hive_path, rel_path)
            table = self.query_one("#val-table", DataTable)
            table.clear(columns=True)
            table.add_columns("Name", "Type", "Data")
            for v in values:
                table.add_row(v['name'], v['type'], v['data'], key=v['name'])

    def _find_hive_path(self, node):
        curr = node
        while curr.parent:
            if curr.data.get("type") == "hive":
                return curr.data["path"]
            curr = curr.parent
        return None

    def _get_relative_key_path(self, node):
        parts = []
        curr = node
        while curr.parent and curr.data.get("type") != "hive":
            parts.insert(0, str(curr.label))
            curr = curr.parent
        return "\\" + "\\".join(parts)

    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        self.selected_value = str(event.row_key.value)
        self.query_one("#btn-reg-update").disabled = False

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.dismiss()
        elif btn == "btn-scan-cbs":
            self.scan_logs()
        elif btn == "btn-reg-update":
            self.update_reg()

    def scan_logs(self):
        if not hasattr(self, 'current_mount'):
            self.notify("Select a partition first", severity="warn")
            return
            
        logs = WindowsSurgeryLib.analyze_sfc_log(self.current_mount)
        view = self.query_one("#log-view", Log)
        view.clear()
        for l in logs:
            prefix = f"[{l['level'].upper()}] "
            view.write_line(f"{prefix}{l['msg']}")

    def update_reg(self):
        new_data = self.query_one("#input-reg-data", Input).value
        hive_path = self._find_hive_path(self.selected_node)
        key_path = self._get_relative_key_path(self.selected_node)
        
        success, msg = WindowsSurgeryLib.write_registry_value(hive_path, key_path, self.selected_value, new_data)
        if success:
            self.notify(msg, severity="success")
        else:
            self.notify(f"Failed: {msg}", severity="error")
