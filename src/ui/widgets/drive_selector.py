from textual.widgets import Select
from rich.markup import escape
import json
import subprocess

class DriveSelector(Select):
    """
    A widget to select block devices and partitions using lsblk.
    """
    def __init__(self, **kwargs):
        super().__init__([], **kwargs)
        
    def on_mount(self):
        self.refresh_drives()
    
    def refresh_drives(self):
        try:
            # -J for JSON, -o for columns. output-all to show empty devices too?
            # We want widely compatible lsblk. JSON is standard in recent util-linux.
            cmd = ["lsblk", "-J", "-o", "NAME,SIZE,TYPE,FSTYPE,LABEL,MOUNTPOINT"]
            res = subprocess.run(cmd, capture_output=True, text=True)
            
            if res.returncode != 0:
                self.set_options([("Error: lsblk failed", "")])
                return

            data = json.loads(res.stdout)
            options = []
            
            # Helper to process devices recursively
            def process_device(dev, indent=""):
                name = dev.get("name")
                size = dev.get("size")
                fstype = dev.get("fstype", "")
                label = dev.get("label", "")
                mount = dev.get("mountpoint", "")
                type_ = dev.get("type", "")
                
                # Filter out loops if needed? No, user might want them.
                
                # Format Label
                # e.g. "sda (500G) ext4 [Root]"
                info_parts = []
                if fstype: info_parts.append(fstype)
                if label: info_parts.append(f"'{label}'")
                if mount: info_parts.append(f"[{mount}]")
                
                info_str = " ".join(info_parts)
                display = f"{indent} {name} ({size}) {info_str}"
                
                # Full path usually /dev/{name}
                path = f"/dev/{name}"
                
                options.append((escape(display), path))
                
                for child in dev.get("children", []):
                    process_device(child, indent + "  └─")
            
            devices = data.get("blockdevices", [])
            if not devices:
                 options.append(("No devices found", ""))
            else:
                 for dev in devices:
                     process_device(dev)
            
            self.set_options(options)
            
            # Attempt to select first option if available
            if options:
                self.value = options[0][1]
                
        except Exception as e:
            self.set_options([(f"Error: {escape(str(e))}", "")])
