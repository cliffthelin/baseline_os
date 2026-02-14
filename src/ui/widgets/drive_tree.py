from textual.widgets import Tree
from ui.icons import Icons
from lib import storage
import os

class DriveTree(Tree):
    """Tree displaying physical drives and partitions."""
    
    def __init__(self, id=None):
        super().__init__("💾 System Drives", id=id)
        
    def on_mount(self):
        self.refresh_drives()
        
    def refresh_drives(self):
        self.clear()
        self.root.expand()
        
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
