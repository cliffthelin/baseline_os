from textual.app import ComposeResult
from textual.widgets import Static, Button, Label
from textual.containers import Container, Vertical, Horizontal
from textual.reactive import reactive
from textual.screen import Screen

from lib.storage import get_disks

class DiskWidget(Static):
    """A widget to display a single disk."""
    def __init__(self, disk_data):
        super().__init__()
        self.disk = disk_data

    def compose(self) -> ComposeResult:
        yield Label(f"💾 {self.disk['name']} ({self.disk['size']})", classes="disk-header")
        yield Label(f"   Model: {self.disk['model']}", classes="disk-model")
        
        if self.disk['partitions']:
            yield Label("   Partitions:", classes="part-header")
            for part in self.disk['partitions']:
                mount = f" -> {part['mountpoint']}" if part['mountpoint'] else ""
                yield Label(f"   ├─ {part['name']} [{part['fs']}] ({part['size']}){mount}", classes="part-row")
        else:
            yield Label("   (No partitions detected)", classes="part-empty")

class Dashboard(Screen):
    def compose(self) -> ComposeResult:
        yield Container(
            Label("System Status: NORMAL", id="status-label"),
            Horizontal(
                Button("🔍 Auto Diagnose", variant="primary", id="btn-diagnose"),
                Button("🛠️ Manual Repair", variant="warning", id="btn-repair"),
                classes="action-bar"
            ),
            Label("Detected Storage Devices:", classes="section-title"),
            Vertical(id="disk-list"),
            id="dashboard-container"
        )

    def on_mount(self) -> None:
        """Load data when screen is mounted."""
        self.refresh_disks()

    def refresh_disks(self):
        disk_container = self.query_one("#disk-list")
        disk_container.remove_children()
        
        disks = get_disks()
        if not disks:
            disk_container.mount(Label("No disks found."))
            return

        for disk in disks:
            disk_container.mount(DiskWidget(disk))
