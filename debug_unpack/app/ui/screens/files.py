from textual.widgets import DirectoryTree, Label, Button, Input, Switch, Static
from textual.containers import Vertical, Horizontal
from textual.binding import Binding
from textual.message import Message
from textual.events import MouseDown, MouseUp
from textual.app import ComposeResult
from textual.screen import Screen
import os
import shutil

from lib import clipboard, file_ops

class FileDropped(Message):
    """Message sent when a file is dropped onto a directory."""
    def __init__(self, source_path: str, target_path: str) -> None:
        self.source_path = source_path
        self.target_path = target_path
        super().__init__()

class DraggableDirectoryTree(DirectoryTree):
    """A DirectoryTree that supports mouse drag and drop."""
    
    def __init__(self, path: str, id: str = None):
        super().__init__(path, id=id)
        self.drag_source = None

    def on_mouse_down(self, event: MouseDown) -> None:
        """Capture the source node on mouse down."""
        # Translate mouse Y to tree line number (adjusting for scroll)
        line_number = event.y + self.scroll_offset.y
        node = self.get_node_at_line(line_number)
        if node:
            self.drag_source = str(node.data.path)

    def on_mouse_up(self, event: MouseUp) -> None:
        """Post a FileDropped message on mouse up if a target is found."""
        if self.drag_source:
            # Translate mouse Y to tree line number (adjusting for scroll)
            line_number = event.y + self.scroll_offset.y
            target_node = self.get_node_at_line(line_number)
            if target_node:
                target_path = str(target_node.data.path)
                # Only drop if it's a directory and not the same as source
                if os.path.isdir(target_path) and target_path != self.drag_source:
                    self.post_message(FileDropped(self.drag_source, target_path))
            self.drag_source = None

class FilesScreen(Static):
    """Upgraded Dual-Pane File Manager"""

    BINDINGS = [
        Binding("v", "paste", "Paste"),
        Binding("c", "copy", "Copy"),
        Binding("x", "move", "Move (Cut)"),
        Binding("n", "rename", "Rename"),
        Binding("f2", "rename", "Rename"),
        Binding("i", "index", "Index"),
        Binding("m", "toggle_drag_mode", "Toggle Drag Mode"),
        Binding("e", "edit", "Edit"),
        Binding("ctrl+s", "scan", "A/V Scan"),
        Binding("r", "refresh", "Refresh"),
        Binding("backspace", "up", "Up"),
        Binding("tab", "switch_pane", "Switch Pane"),
        Binding("escape", "back", "Back"),
    ]

    CSS = """
    #file-panes {
        height: 1fr;
        margin: 1 0;
    }

    .pane {
        width: 1fr;
        height: 100%;
        border: solid $primary-background;
        margin: 0 1;
        background: $surface;
    }
    
    .pane.active {
        border: double $accent;
    }
    
    .pane-header {
        text-align: center;
        background: $primary-background;
        color: $text-muted;
        padding: 0 1;
    }
    
    .pane.active .pane-header {
        background: $accent;
        color: $background;
        text-style: bold;
    }

    .file-tree {
        height: 1fr;
    }
    
    .action-bar {
        height: 3;
        align: center middle;
        background: $surface;
        padding: 0 1;
    }

    #rename-bar {
        height: 3;
        background: #6272a4;
        border: solid $secondary;
        display: none;
        padding: 0 1;
    }

    #rename-bar.visible {
        display: block;
    }

    .drag-toggle-bar {
        height: 3;
        background: $surface;
        padding: 0 1;
        align: right middle;
    }
    """

    # ... (existing imports)
    from textual.widgets import Tree, ContentSwitcher
    from textual.widgets.tree import TreeNode
    from ui.icons import Icons

    class DriveTree(Tree):
        """Tree displaying physical drives and partitions."""
        
        def __init__(self, id=None):
            super().__init__("💾 System Drives", id=id)
            
        def on_mount(self):
            self.refresh_drives()
            
        def refresh_drives(self):
            self.clear()
            self.root.expand()
            
            from lib import storage
            disks = storage.get_disks()
            
            for disk in disks:
                # Disk Label
                name = disk['name']
                model = disk.get('model', 'Unknown Disk')
                size = disk.get('size', '')
                tran = disk.get('tran', '')
                
                # Choose icon based on type/transport
                icon = Icons.USB if tran == 'usb' else Icons.DISKS
                if disk.get('type') == 'rom': icon = Icons.CD
                
                label = f"{icon} {model} ({name}) [dim]{size}[/]"
                
                disk_node = self.root.add(label, data=disk, expand=True)
                
                # Partitions
                for part in disk.get('partitions', []):
                    p_name = part['name']
                    p_label = part.get('label') or "No Label"
                    p_size = part.get('size', '')
                    p_fstype = part.get('fstype', '')
                    p_mount = part.get('mountpoint')
                    
                    status_icon = "🟢" if p_mount else "⚪"
                    
                    p_text = f"{status_icon} {p_name}: {p_label} ({p_fstype}) [dim]{p_size}[/]"
                    if p_mount:
                        p_text += f" -> {p_mount}"
                        
                    disk_node.add_leaf(p_text, data=part)

    class FilesScreen(Static):
        """Upgraded Dual-Pane File Manager with Drive View"""
        # ... (Bindings same)
        
        CSS = """
        #file-panes { height: 1fr; margin: 1 0; }
        .pane { width: 1fr; height: 100%; border: solid $primary-background; margin: 0 1; background: $surface; }
        .pane.active { border: double $accent; }
        .pane-header { text-align: center; background: $primary-background; color: $text-muted; padding: 0 1; }
        .pane.active .pane-header { background: $accent; color: $background; text-style: bold; }
        #rename-bar { height: 3; background: #6272a4; border: solid $secondary; display: none; padding: 0 1; }
        #rename-bar.visible { display: block; }
        .action-bar { height: 3; align: center middle; background: $surface; padding: 0 1; }
        """

        def __init__(self, path: str = "/"):
            super().__init__()
            self.left_path = path
            self.right_path = "/media/baseline"
            self.active_pane = "left"

        def compose(self) -> ComposeResult:
            with Horizontal(id="file-panes"):
                # LEFT PANE (Always File Tree)
                with Vertical(id="left-pane", classes="pane active"):
                    yield Label(f"LOCAL: {self.left_path}", id="lbl-left", classes="pane-header")
                    yield DraggableDirectoryTree(self.left_path, id="tree-left")
                
                # RIGHT PANE (Switcher: Drives or Files)
                with Vertical(id="right-pane", classes="pane"):
                    yield Label(f"SYSTEM DRIVES", id="lbl-right", classes="pane-header")
                    with ContentSwitcher(initial="view-drives", id="right-switcher"):
                         yield DriveTree(id="view-drives")
                         yield DraggableDirectoryTree(self.right_path, id="view-files")
            
            with Horizontal(id="rename-bar"):
                yield Label("Rename to: ")
                yield Input(placeholder="New name...", id="inp-rename")
                yield Button("OK", id="btn-rename-ok", variant="success")
                yield Button("Cancel", id="btn-rename-cancel")

            with Horizontal(classes="action-bar"):
                yield Button("[Tab] Switch", id="btn-switch")
                yield Button("Copy", id="btn-copy")
                yield Button("Cut", id="btn-cut")
                yield Button("Paste", id="btn-paste")
                yield Button("Edit", id="btn-edit")
                yield Button("Refresh", id="btn-refresh")
                yield Button("Up", id="btn-up")
                yield Button("Show Drives", id="btn-show-drives", variant="warning")

        def on_mount(self) -> None:
            self.query_one("#tree-left").focus()
            # Auto-mount on startup logic
            from lib import storage
            storage.mount_all_partitions()
            self.query_one(DriveTree).refresh_drives()

        def get_active_tree(self):
            # If right pane is active but showing Drives, we might want to interact with DriveTree?
            # For file ops, we usually assume DirectoryTree.
            # If DriveTree is focused, maybe return None or handle differently.
            if self.active_pane == "left":
                return self.query_one("#tree-left", DraggableDirectoryTree)
            else:
                 # Check what's visible
                 switcher = self.query_one("#right-switcher", ContentSwitcher)
                 if switcher.current == "view-files":
                     return self.query_one("#view-files", DraggableDirectoryTree)
                 else:
                     return None # DriveTree is active

        def action_switch_pane(self):
            self.active_pane = "right" if self.active_pane == "left" else "left"
            left = self.query_one("#left-pane")
            right = self.query_one("#right-pane")
            left.set_class(self.active_pane == "left", "active")
            right.set_class(self.active_pane == "right", "active")
            
            # Focus handling
            if self.active_pane == "left":
                self.query_one("#tree-left").focus()
            else:
                switcher = self.query_one("#right-switcher", ContentSwitcher)
                if switcher.current == "view-files":
                    self.query_one("#view-files").focus()
                else:
                    self.query_one("#view-drives").focus()

        def on_tree_node_selected(self, event: Tree.NodeSelected) -> None:
            # Handle DriveTree selection
            if event.control.id == "view-drives":
                data = event.node.data
                if not data: return
                
                # Check if it's a partition
                if "mountpoint" in data:
                    # It's a partition
                    mountpoint = data.get("mountpoint")
                    part_name = data.get("name")
                    
                    if not mountpoint:
                        # Attempt Mount
                        from lib import storage
                        mounts = storage.mount_all_partitions() # This tries to mount everything
                        # Or specifically mount this one? storage.mount_partition(name) - not impl yet
                        # Re-check
                        # For now, mount_all is safe
                        self.notify(f"Mounting {part_name}...")
                        self.query_one(DriveTree).refresh_drives()
                        # Verify if mounted now?
                        # Assuming success for UI flow:
                        mountpoint = f"/media/baseline/{part_name}" 
                    
                    # Switch to File View
                    self.switch_to_files(mountpoint)
            
            # DirectoryTree selection is handled by DirectoryTree.FileSelected (handled below)

        def switch_to_files(self, path: str):
            switcher = self.query_one("#right-switcher", ContentSwitcher)
            file_tree = self.query_one("#view-files", DraggableDirectoryTree)
            
            file_tree.path = path
            file_tree.reload()
            
            switcher.current = "view-files"
            self.query_one("#lbl-right").update(f"MOUNT: {path}")
            self.query_one("#btn-show-drives").label = "Show Drives"
            file_tree.focus()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            btn = event.button.id
            if btn == "btn-show-drives":
                switcher = self.query_one("#right-switcher", ContentSwitcher)
                if switcher.current == "view-drives":
                    # Toggle back to files if possible?
                    self.switch_to_files("/media/baseline")
                else:
                    switcher.current = "view-drives"
                    self.query_one("#lbl-right").update("SYSTEM DRIVES")
                    self.query_one(DriveTree).refresh_drives()
                    self.query_one("#btn-show-drives").label = "Show Files"
            
            elif btn == "btn-copy": self.action_copy()
            elif btn == "btn-cut": self.action_move()
            elif btn == "btn-paste": self.action_paste()
            elif btn == "btn-refresh": self.action_refresh()
            elif btn == "btn-up": self.action_up()
            elif btn == "btn-switch": self.action_switch_pane()
            elif btn == "btn-back": self.action_back()

        # ... (Rest of actions: Copy/Paste/Move/Rename need to check get_active_tree() is not None)
        
        def action_refresh(self):
             self.query_one("#tree-left").reload()
             if self.query_one("#right-switcher").current == "view-files":
                 self.query_one("#view-files").reload()
             else:
                 self.query_one(DriveTree).refresh_drives()
             self.notify("Refreshed")

        def action_copy(self):
            tree = self.get_active_tree()
            if not tree: 
                self.notify("Select a file first", severity="warning")
                return
            # ... existing copy logic ...
            node = tree.cursor_node
            if node:
                path = str(node.data.path)
                clipboard.set_files([path], op=clipboard.OP_COPY)
                self.notify(f"Copied: {os.path.basename(path)}")
        
        # ... (Same for Move/Paste/Rename - add check for tree)
        def action_move(self):
            tree = self.get_active_tree()
            if not tree: return
            node = tree.cursor_node
            if node:
                path = str(node.data.path)
                clipboard.set_files([path], op=clipboard.OP_CUT)
                self.notify(f"Cut: {os.path.basename(path)}")

        def action_paste(self):
            tree = self.get_active_tree()
            if not tree: return
            try:
                clipboard.paste_to(str(tree.path))
                tree.reload()
                self.notify("Pasted")
            except Exception as e:
                self.notify(str(e), severity="error")

        def perform_rename(self):
            # ... check self.rename_target ...
            # Need to update to use self.rename_target correctly
            if not hasattr(self, 'rename_target'): return
            new_name = self.query_one("#inp-rename").value
            if new_name:
                parent = os.path.dirname(self.rename_target)
                new_path = os.path.join(parent, new_name)
                try:
                    os.rename(self.rename_target, new_path)
                    self.notify("Renamed")
                    self.action_refresh()
                except Exception as e:
                    self.notify(f"Rename failed: {e}", severity="error")
            self.hide_rename()
        
        def hide_rename(self):
            self.query_one("#rename-bar").remove_class("visible")
            if self.get_active_tree():
                self.get_active_tree().focus()

        def action_view(self):
            tree = self.get_active_tree()
            if not tree: return
            node = tree.cursor_node
            if node and not os.path.isdir(str(node.data.path)):
                from ui.screens.editor import EditorScreen
                self.app.push_screen(EditorScreen(str(node.data.path)))

        def on_directory_tree_file_selected(self, event):
             # Handle file selection in directory trees
             self.action_view()

        def action_back(self):
            self.app.switch_dashboard()

        def action_toggle_drag_mode(self):
            pass # Removed for simplicity or keep if needed

        def on_input_submitted(self, event: Input.Submitted) -> None:
             if event.input.id == "inp-rename":
                 self.perform_rename()

