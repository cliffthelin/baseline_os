from textual.app import ComposeResult
from textual.widgets import Label, Button, Header, Footer, Select, Static, SelectionList, Log
from textual.containers import Container, Vertical, Horizontal
from textual.screen import Screen
from lib.storage import get_partitions
from lib.boot_repair_tasks import ChrootManager

class ChrootRepairScreen(Screen):
    """
    Advanced Chroot Repair Console.
    Automates mounting, binding, and chrooting.
    """
    BINDINGS = [
        ("escape", "back", "Back"),
    ]

    CSS = """
    ChrootRepairScreen {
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
        overflow-y: scroll;
    }
    
    .action-row {
        height: auto;
        padding: 1 0;
    }
    
    Button {
        margin-right: 1;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("🔧 CHROOT REPAIR CONSOLE", classes="header-title")
        
        # Step 1: Mount Target
        with Vertical(classes="step-container"):
            yield Label("1. Select Root Partition", classes="section-title")
            yield Select([], id="sel-root", prompt="Select Linux Root Partition")
            
            yield Label("2. Select EFI Partition (Optional)", classes="section-title")
            yield Select([], id="sel-efi", prompt="Select EFI System Partition (or Skip)")
            
            yield Button("Mount & Bind System", id="btn-mount", variant="primary")

        # Step 2: Actions
        with Vertical(classes="step-container", id="action-panel"):
            yield Label("3. Repair Actions (Inside Chroot)", classes="section-title")
            with Horizontal(classes="action-row"):
                yield Button("Reinstall GRUB (Auto)", id="btn-reinstall", disabled=True)
                yield Button("Run update-grub", id="btn-update", disabled=True)
                yield Button("Shell (Simulated)", id="btn-shell", disabled=True)
        
        # Log
        yield Label("Operation Log:", classes="label")
        yield Log(id="log-view", highlight=True)
        
        with Horizontal(classes="action-bar"):
            yield Button("Back / Cleanup", id="btn-back", variant="error")

    def on_mount(self):
        self.manager = ChrootManager()
        self.mounted = False
        self.refresh_partitions()

    def refresh_partitions(self):
        parts = get_partitions()
        opts = []
        for p in parts:
            label = f"{p['name']} ({p['size']}) - {p.get('fs', 'unknown')}"
            opts.append((label, p['path']))
        
        self.query_one("#sel-root", Select).set_options(opts)
        
        efi_opts = [("Skip EFI Mount", "none")] + opts
        self.query_one("#sel-efi", Select).set_options(efi_opts)

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        if btn == "btn-back":
            self.action_back()
        elif btn == "btn-mount":
            self.do_mount()
        elif btn == "btn-reinstall":
            self.do_reinstall()
        elif btn == "btn-update":
            self.do_update()
        elif btn == "btn-shell":
            self.do_shell()

    def action_back(self):
        if self.mounted:
            self.append_log("Cleaning up mounts...")
            self.manager.cleanup()
        self.dismiss()

    def do_mount(self):
        root = self.query_one("#sel-root", Select).value
        efi = self.query_one("#sel-efi", Select).value
        
        if not root or root == Select.BLANK:
            self.notify("Please select a Root Partition", severity="error")
            return
            
        self.append_log(f"Mounting Root: {root}")
        ok, msg = self.manager.mount_target(root)
        self.append_log(msg)
        if not ok: return
        
        if efi and efi != "none":
            self.append_log(f"Mounting EFI: {efi}")
            ok, msg = self.manager.mount_efi(efi)
            self.append_log(msg)
            if not ok: return
            
        self.append_log("Binding /dev, /proc, /sys...")
        ok, msg = self.manager.bind_mounts()
        self.append_log(msg)
        if not ok: return
        
        self.mounted = True
        self.query_one("#btn-reinstall").disabled = False
        self.query_one("#btn-update").disabled = False
        self.query_one("#btn-shell").disabled = False
        self.query_one("#btn-mount").disabled = True
        self.notify("Chroot Environment Ready!", severity="success")

    def do_reinstall(self):
        # Infer disk from root partition?? Usually /dev/sda from /dev/sda1
        # Simple heuristic
        root = self.query_one("#sel-root", Select).value
        disk = "".join([c for c in root if not c.isdigit()]) # /dev/sda1 -> /dev/sda
        
        self.append_log(f"Reinstalling GRUB to {disk}...")
        code, out = self.manager.reinstall_grub(disk)
        self.append_log(f"Exit Code: {code}")
        self.append_log(out)
        if code == 0:
            self.notify("GRUB Reinstalled Successfully", severity="success")
        else:
             self.notify("Reinstall Failed", severity="error")

    def do_update(self):
        self.append_log("Running update-grub...")
        code, out = self.manager.update_grub()
        self.append_log(f"Exit Code: {code}")
        self.append_log(out)
        if code == 0:
             self.notify("Config Updated", severity="success")

    def do_shell(self):
        # Not a real shell in TUI, just a message
        self.append_log("Interactive Shell context is complex to embed here.")
        self.append_log("Mock: Entered Shell. Type 'exit' to leave. (Simulated)")
