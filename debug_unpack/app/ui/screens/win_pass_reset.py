from textual.app import ComposeResult
from textual.widgets import Label, Button, Header, Footer, Select, Static, SelectionList, Log
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen
from lib.storage import get_partitions
import os
import subprocess

class WinPassResetScreen(Screen):
    """
    Windows Password Reset Tool (chntpw GUI).
    """
    BINDINGS = [
        ("escape", "back", "Back"),
    ]

    CSS = """
    WinPassResetScreen {
        background: $background;
    }
    
    .step-container {
        padding: 1;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface;
    }
    
    .section-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    #log-view {
        height: 1fr;
        border: solid $primary-background;
        background: $background;
    }
    """
    
    MOUNT_POINT = "/mnt/windows_temp"

    def compose(self) -> ComposeResult:
        yield Label("🔐 WINDOWS PASSWORD RESET (chntpw)", classes="header-title")
        
        with Vertical(classes="step-container"):
            yield Label("1. Select Windows Partition", classes="section-title")
            yield Select([], id="sel-win-part", prompt="Select NTFS Partition")
            yield Button("Mount & Scan Users", id="btn-scan", variant="primary")
            
        with Vertical(classes="step-container"):
            yield Label("2. Select User Account", classes="section-title")
            yield Select([], id="sel-user", prompt="Select User to Reset", disabled=True)
            
            with Horizontal():
                yield Button("Clear Password", id="btn-clear", variant="warning", disabled=True)
                yield Button("Unlock Account", id="btn-unlock", variant="warning", disabled=True)
                yield Button("Promote to Admin", id="btn-admin", variant="error", disabled=True)

        yield Label("Operation Log:", classes="label")
        yield Log(id="log-view", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Back", id="btn-back")

    def on_mount(self):
        self.refresh_partitions()

    def refresh_partitions(self):
        parts = get_partitions()
        opts = []
        for p in parts:
            if "ntfs" in p.get('fs', '').lower() or "windows" in p.get('name', '').lower():
                label = f"{p['name']} ({p['size']}) - {p.get('fs', 'unknown')}"
                opts.append((label, p['path']))
        
        # Mock Option
        if os.environ.get("BASELINE_MOCK"):
            opts.append(("Mock Windows Partition (100GB)", "/dev/mock_win"))
            
        self.query_one("#sel-win-part", Select).set_options(opts)

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.action_back()
        elif btn == "btn-scan":
            self.scan_users()
        elif btn == "btn-clear":
            self.modify_user("1") # 1 = Clear (blank) user password
        elif btn == "btn-unlock":
            self.modify_user("2") # 2 = Unlock and enable user account
        elif btn == "btn-admin":
            self.modify_user("3") # 3 = Promote user to Administrator

    def action_back(self):
        self.unmount_cleanup()
        self.dismiss()

    def unmount_cleanup(self):
        if os.path.exists(self.MOUNT_POINT):
            self.append_log("Unmounting...")
            if not os.environ.get("BASELINE_MOCK"):
                subprocess.run(["umount", self.MOUNT_POINT], check=False)

    def scan_users(self):
        part = self.query_one("#sel-win-part", Select).value
        if not part:
            self.notify("Select a partition first.", severity="error")
            return
            
        self.append_log(f"Mounting {part}...")
        
        if not os.path.exists(self.MOUNT_POINT):
            os.makedirs(self.MOUNT_POINT, exist_ok=True)
            
        # Mount Logic
        if os.environ.get("BASELINE_MOCK"):
            self.append_log("Mock: Mounted successfully.")
            self.sam_path = "/dev/null" # Placeholder
        else:
            try:
                subprocess.run(["mount", part, self.MOUNT_POINT], check=True)
                # Find SAM
                sam_locs = [
                    "Windows/System32/config/SAM",
                    "WINDOWS/system32/config/SAM",
                    "Windows/System32/config/sam"
                ]
                found = False
                for s in sam_locs:
                    p = os.path.join(self.MOUNT_POINT, s)
                    if os.path.exists(p):
                        self.sam_path = p
                        found = True
                        break
                
                if not found:
                    self.append_log("Error: SAM file not found in common locations.")
                    return
                    
            except Exception as e:
                self.append_log(f"Mount failed: {e}")
                return

        # List Users (chntpw -l)
        self.append_log("Scanning SAM for users...")
        users = []
        if os.environ.get("BASELINE_MOCK"):
            users = [("Administrator", "Admin"), ("User", "User"), ("Guest", "Guest")]
        else:
            try:
                # Output format is complex, simplistic parsing
                # chntpw -l returns table
                res = subprocess.check_output(["chntpw", "-l", self.sam_path], text=True)
                for line in res.splitlines():
                    if "|" in line and not "RID" in line:
                         parts = line.split("|")
                         if len(parts) > 1:
                             u = parts[1].strip()
                             users.append((u, u))
            except Exception as e:
                self.append_log(f"Scan failed: {e}")
        
        if users:
            self.query_one("#sel-user", Select).set_options(users)
            self.query_one("#sel-user").disabled = False
            self.query_one("#btn-clear").disabled = False
            self.query_one("#btn-unlock").disabled = False
            self.query_one("#btn-admin").disabled = False
            self.notify(f"Found {len(users)} users.", severity="success")
        else:
            self.append_log("No users found or parsing error.")

    def modify_user(self, mode_code):
        user = self.query_one("#sel-user", Select).value
        if not user: return
        
        self.append_log(f"Applying Action {mode_code} to user '{user}'...")
        
        if os.environ.get("BASELINE_MOCK"):
            self.append_log(f"Mock: Processed {mode_code} on {user}. Success.")
            self.notify("Operation Successful (Mock)", severity="success")
            return
            
        # chntpw interactive mode is hard to wrap.
        # Use -u <user> followed by piping input?
        # chntpw -u user sam <<< "1\nq\ny" 
        # 1=Clear, q=quit, y=write
        
        input_str = f"{mode_code}\nq\ny\n"
        
        try:
            cmd = ["chntpw", "-u", user, self.sam_path]
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            out, err = proc.communicate(input=input_str)
            
            self.append_log(out)
            if proc.returncode == 0:
                self.notify("Operation Successful", severity="success")
            else:
                self.notify("Operation Failed", severity="error")
        except Exception as e:
            self.append_log(f"Execution Error: {e}")
