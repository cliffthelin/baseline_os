from textual.app import ComposeResult
from textual.widgets import Static, Label, Button, DataTable, ListView, ListItem, ContentSwitcher, Markdown
from textual.containers import Container, Vertical, Horizontal, VerticalScroll
from textual.screen import Screen
from textual.binding import Binding
import subprocess
import json
from rich.text import Text

# Libraries
from lib.hardware import get_hardware_info
from lib.storage import get_disks # Fallback/Complementary

class DiskManagementScreen(Vertical):
    """
    Advanced Disk & Partition Management interface.
    """
    CSS = """
    #disk-sidebar {
        width: 20;
        height: 1fr;
        border-right: solid $primary-background;
        background: $surface;
    }
    
    #disk-content {
        height: 1fr;
        padding: 0;
    }

    .disk-item-label {
        height: 1;
        padding: 0 1;
    }
    
    #partition-table {
        height: 1fr;
        border: none;
        margin: 0;
    }
    
    .disk-header-info {
        height: auto;
        background: $surface;
        padding: 1;
        border-bottom: solid $primary-background;
    }
    
    #preview-container {
        height: 12;
        background: $background;
        border-top: solid $primary-background;
        padding: 1;
    }

    .preview-header {
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }

    #md-preview {
        height: 1fr;
    }

    .mount-error-box {
        background: $error-background;
        color: $error;
        padding: 1;
        margin-bottom: 1;
    }

    .ai-action-bar {
        height: 3;
        align: right middle;
    }
    """

    def compose(self) -> ComposeResult:
        with Horizontal():
            # Left Sidebar: Disk List
            with Vertical(id="disk-sidebar"):
                yield Label("💾 PHYSICAL DISKS", classes="section-sub")
                yield ListView(id="disk-list")
            
            # Right Content: Details & Partitions
            with Vertical(id="disk-content"):
                # Disk Info Header
                with Horizontal(classes="disk-header-info"):
                    with Vertical():
                         yield Label("Disk Details", classes="header-title", id="lbl-disk-title")
                         yield Label("Model: ", id="lbl-model")
                         yield Label("Size: ", id="lbl-size")
                    with Vertical(classes="action-grid"):
                         yield Button("Partition (cfdisk)", id="btn-cfdisk")
                         yield Button("SMART Info", id="btn-smart")
                         yield Button("Wipe (Nwipe)", id="btn-nwipe", variant="error")

                yield Label("Partitions:", classes="section-sub")
                yield DataTable(id="partition-table", cursor_type="row")
                
                # Preview Section
                with Vertical(id="preview-container"):
                    yield Label("PARTITION PREVIEW", classes="preview-header")
                    with ContentSwitcher(initial="preview-loading", id="preview-switcher"):
                        yield Label("Select a partition to preview contents...", id="preview-loading")
                        with VerticalScroll(id="preview-content"):
                            yield Markdown(id="md-preview")
                        with Vertical(id="preview-error-box"):
                            yield Label("", id="lbl-mount-error", classes="mount-error-box")
                            with Horizontal(classes="ai-action-bar"):
                                yield Button("Send to AI Assistant", id="btn-ai-mount-fix", variant="warning")

                # Actions
                with Horizontal(classes="action-grid"):
                    yield Button("Mount", id="btn-mount", variant="success")
                    yield Button("Unmount", id="btn-unmount", variant="error")
                    yield Button("Explore", id="btn-explore", variant="primary")
                    yield Button("Check FS", id="btn-check-fs", variant="warning")
                    yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_disks()

    def refresh_disks(self):
        # 1. Get Hardware Info (inxi) for rich details
        hw_info = get_hardware_info()
        # Correctly use standardized 'Drives' key
        self.drives_map = {d.get('name', ''): d for d in hw_info.get('Drives', [])}
        
        # 2. Get Live Disks (lsblk)
        try:
            res = subprocess.run(["lsblk", "-d", "-n", "-o", "NAME,SIZE,MODEL"], capture_output=True, text=True)
            lines = res.stdout.strip().splitlines()
        except:
            lines = []

        list_view = self.query_one("#disk-list")
        list_view.clear()
        
        self.listed_devices = []
        self.device_id_map = {}

        if not lines:
             # Fallback to inxi only
             for i, (path, data) in enumerate(self.drives_map.items()):
                 widget_id = f"disk_item_{i}"
                 self.device_id_map[widget_id] = path
                 list_view.append(ListItem(Label(f"💿 {os.path.basename(path)} ({data.get('size')})"), id=widget_id))
                 self.listed_devices.append(path)
        else:
            for i, line in enumerate(lines):
                parts = line.split()
                if not parts: continue
                name = parts[0]
                dev_path = f"/dev/{name}"
                
                inxi_data = self.drives_map.get(dev_path, {})
                size = parts[1] if len(parts) > 1 else "?"
                
                self.listed_devices.append(dev_path)
                widget_id = f"disk_item_{i}"
                self.device_id_map[widget_id] = dev_path
                list_view.append(ListItem(Label(f"💿 {name} ({size})"), id=widget_id))

        if self.listed_devices:
             list_view.index = 0
             self.select_disk(self.listed_devices[0])

    def on_list_view_selected(self, event: ListView.Selected):
        if event.item and event.item.id:
            dev_path = self.device_id_map.get(event.item.id)
            if dev_path:
                self.select_disk(dev_path)

    def select_disk(self, dev_path):
        self.selected_disk = dev_path
        inxi_data = self.drives_map.get(dev_path, {})
        
        self.query_one("#lbl-disk-title").update(f"Selected: {dev_path}")
        self.query_one("#lbl-model").update(f"Model: {inxi_data.get('model', 'Unknown')}")
        self.query_one("#lbl-size").update(f"Size: {inxi_data.get('size', 'Unknown')}")
        
        self.refresh_partitions(dev_path)

    def refresh_partitions(self, dev_path):
        table = self.query_one("#partition-table")
        table.clear(columns=True)
        table.add_columns("Part", "Size", "FS", "Mountpoint", "Label")
        
        try:
            cmd = ["lsblk", "-J", "-o", "NAME,SIZE,FSTYPE,MOUNTPOINT,LABEL", dev_path]
            res = subprocess.run(cmd, capture_output=True, text=True)
            if res.returncode == 0:
                data = json.loads(res.stdout)
                blockdevices = data.get('blockdevices', [])
                if not blockdevices: return
                
                def process_node(node):
                    self.add_part_row(table, node)
                    for child in node.get('children', []):
                        process_node(child)

                # Process root node if it has a type, otherwise just children
                root_dev = blockdevices[0]
                if root_dev.get('fstype'):
                    process_node(root_dev)
                else:
                    for child in root_dev.get('children', []):
                        process_node(child)
        except Exception as e:
            table.add_row("Error", str(e), "", "", "")

    def add_part_row(self, table, part_data):
        name = part_data.get('name', '??')
        size = part_data.get('size', '')
        fstype = part_data.get('fstype', '')
        mount = part_data.get('mountpoint', '')
        label = part_data.get('label', '')
        
        if mount:
            name_txt = Text(f"🟢 {name}", style="bold green")
        elif "crypto_LUKS" in fstype:
            name_txt = Text(f"🔒 {name}", style="bold yellow")
        else:
            name_txt = Text(f"📄 {name}")
            
        full_path = f"/dev/{name}"
        table.add_row(name_txt, size, fstype, mount or "", label or "", key=full_path)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.app.switch_dashboard()
        elif btn == "btn-refresh":
            self.refresh_disks()
        elif btn == "btn-cfdisk":
            if hasattr(self, 'selected_disk'):
                 self.app.run_native_tool(["cfdisk", self.selected_disk], f"Partitioning {self.selected_disk}")
                 self.refresh_disks()
        elif btn == "btn-mount":
             self.mount_selected_partition()
        elif btn == "btn-unmount":
             self.unmount_selected_partition()
        elif btn == "btn-check-fs":
             self.check_filesystem()
        elif btn == "btn-smart":
             if hasattr(self, 'selected_disk'):
                  self.app.run_native_tool(["smartctl", "-a", self.selected_disk], f"SMART Data: {self.selected_disk}")
        elif btn == "btn-nwipe":
             if hasattr(self, 'selected_disk'):
                  self.app.run_native_tool(["nwipe", "--device", self.selected_disk], f"Secure Wipe {self.selected_disk}")
                  self.refresh_disks()
        elif btn == "btn-explore":
             self.action_explore()
        elif btn == "btn-ai-mount-fix":
             self.action_send_to_ai()

    def get_selected_partition(self):
        table = self.query_one("#partition-table")
        try:
            coord = table.cursor_coordinate
            row_key = table.coordinate_to_cell_key(coord).row_key
            return str(row_key.value)
        except:
            return None

    def check_filesystem(self):
        part = self.get_selected_partition()
        if not part:
            self.notify("Select a partition first", severity="warning")
            return
            
        # Detect FS
        try:
            res_fs = subprocess.run(["lsblk", "-no", "FSTYPE", part], capture_output=True, text=True)
            fstype = res_fs.stdout.strip().lower()
        except:
            fstype = "unknown"

        if "ntfs" in fstype:
            cmd = ["ntfsfix", "-v", part]
            title = f"Fixing NTFS: {part}"
        elif "ext" in fstype:
            cmd = ["e2fsck", "-p", "-f", part]
            title = f"Checking Ext4: {part}"
        elif "fat" in fstype:
            cmd = ["dosfsck", "-a", "-v", part]
            title = f"Checking FAT: {part}"
        else:
            self.notify(f"Manual check required for {fstype}", severity="warning")
            cmd = ["fsck", part]
            title = f"Checking Filesystem: {part}"
            
        self.app.run_native_tool(cmd, title)
        self.refresh_partitions(self.selected_disk)

    def mount_selected_partition(self):
        part = self.get_selected_partition()
        if not part:
            self.notify("Select a partition first", severity="warning")
            return
            
        mount_point = f"/mnt/recovery/{os.path.basename(part)}"
        try:
            subprocess.run(["mkdir", "-p", mount_point], check=True)
            res = subprocess.run(["mount", part, mount_point], capture_output=True, text=True)
            if res.returncode == 0:
                self.notify(f"Mounted to {mount_point}", severity="success")
            else:
                self.notify(f"Mount failed: {res.stderr}", severity="error")
        except Exception as e:
            self.notify(f"Error: {e}", severity="error")
        self.refresh_partitions(self.selected_disk)

    def unmount_selected_partition(self):
        part = self.get_selected_partition()
        if not part:
            self.notify("Select a partition first", severity="warning")
            return
            
        try:
            res = subprocess.run(["umount", part], capture_output=True, text=True)
            if res.returncode == 0:
                self.notify(f"Unmounted {part}", severity="success")
            else:
                self.notify(f"Unmount failed: {res.stderr}", severity="error")
        except Exception as e:
            self.notify(f"Error: {e}", severity="error")
        self.refresh_partitions(self.selected_disk)

    def on_data_table_row_selected(self, event: DataTable.RowSelected):
        """When a partition is clicked, auto-mount and preview."""
        part_path = str(event.row_key.value)
        self.auto_mount_and_preview(part_path)

    def auto_mount_and_preview(self, part_path: str):
        """Attempt to mount and list contents for preview."""
        switcher = self.query_one("#preview-switcher")
        switcher.current = "preview-loading"
        self.query_one("#preview-loading").update(f"Analyzing {part_path}...")

        # 1. Detect if already mounted
        try:
            res = subprocess.run(["lsblk", "-no", "MOUNTPOINT", part_path], capture_output=True, text=True)
            mount_point = res.stdout.strip()
        except:
            mount_point = ""

        # 2. If not mounted, try auto-mount
        temp_mount = False
        if not mount_point:
            mount_point = f"/mnt/recovery/{os.path.basename(part_path)}"
            try:
                subprocess.run(["mkdir", "-p", mount_point], check=True)
                mres = subprocess.run(["mount", part_path, mount_point], capture_output=True, text=True)
                if mres.returncode == 0:
                    temp_mount = True
                    self.notify(f"Auto-mounted {part_path} for preview", severity="info")
                else:
                    self.show_mount_error(part_path, mres.stderr)
                    return
            except Exception as e:
                self.show_mount_error(part_path, str(e))
                return

        # 3. List contents
        try:
            lres = subprocess.run(["ls", "-F", mount_point], capture_output=True, text=True)
            files = lres.stdout.strip()
            if not files:
                files = "(Empty Directory)"
            
            md_text = f"**Root Folder Preview ({mount_point}):**\n\n```\n{files}\n```"
            self.query_one("#md-preview", Markdown).update(md_text)
            switcher.current = "preview-content"
        except Exception as e:
            self.show_mount_error(part_path, f"Failed to list directory: {e}")

    def show_mount_error(self, part_path, error_msg):
        switcher = self.query_one("#preview-switcher")
        self.query_one("#lbl-mount-error").update(f"❌ UNABLE TO MOUNT: {error_msg}")
        switcher.current = "preview-error-box"
        self.last_mount_error = error_msg
        self.last_failed_part = part_path

    def action_send_to_ai(self):
        """Prepare context and send mount failure to AI."""
        part = self.last_failed_part
        err = self.last_mount_error
        
        # Get low level details
        try:
            res = subprocess.run(["file", "-s", part], capture_output=True, text=True)
            details = res.stdout.strip()
        except:
            details = "Unknown"

        prompt = f"Partition {part} failed to mount with error: {err}.\nDetails: {details}.\n\nSuggest a fix command."
        
        from lib.gemini_client import GeminiClient
        
        client = GeminiClient()
        if client.api_key:
             self.notify("Consulting Gemini for a solution...")
             def get_fix():
                 fix = client.generate_content(prompt)
                 self.app.call_from_thread(self._on_ai_fix_ready, part, fix)
             
             import threading
             threading.Thread(target=get_fix, daemon=True).start()
        else:
             self.notify("AI Key missing, unable to assist.", severity="warning")

    def _on_ai_fix_ready(self, part, fix):
        from ui.screens.startup_registry import AIFixReviewModal
        self.app.push_screen(AIFixReviewModal(part, fix), self._on_fix_applied)

    def _on_fix_applied(self, success):
        if success:
            self.refresh_partitions(self.selected_disk)
            self.auto_mount_and_preview(self.last_failed_part)

    def action_explore(self):
        """Navigate to Files screen at partition mount point."""
        part = self.get_selected_partition()
        if not part: return
        
        try:
            res = subprocess.run(["lsblk", "-no", "MOUNTPOINT", part], capture_output=True, text=True)
            mount_point = res.stdout.strip()
            if mount_point:
                from ui.screens.files import FilesScreen
                self.app.switch_content(FilesScreen(initial_path=mount_point))
            else:
                self.notify("Partition not mounted. Try mounting it first.", severity="warning")
        except:
            pass
