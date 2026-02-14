"""
Backup Wizard Screen - Interactive UI for partition backup/restore.
"""
from textual.app import ComposeResult
from textual.widgets import Label, Button, Select, Input, Log, ProgressBar, Static
from textual.containers import Vertical, Horizontal, ScrollableContainer
from textual.screen import Screen
from textual.binding import Binding
from lib.storage import get_partitions
from lib.backup import backup_partition, restore_partition, get_backup_size_estimate, list_backup_files
import os
import threading


class BackupWizard(Vertical):
    """
    Interactive wizard for backing up partitions to compressed images.
    Embedded Widget version.
    """
    
    CSS = """
    BackupWizard {
        background: $background;
        height: 1fr;
    }
    
    .panel-box {
        padding: 1;
        border: solid $secondary;
        margin-bottom: 1;
        background: $surface;
    }
    
    .panel-title {
        color: $accent;
        text-style: bold;
        margin-bottom: 1;
    }
    
    .warning-box {
        background: rgba(255, 165, 0, 0.1);
        border: solid $warning;
        padding: 1;
        margin-bottom: 1;
    }
    
    #log-view {
        height: 1fr;
        min-height: 8;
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
    
    #input-dest {
        width: 100%;
    }
    
    .size-label {
        color: $text-muted;
        text-style: italic;
    }
    
    ProgressBar {
        margin: 1 0;
    }
    """

    def compose(self) -> ComposeResult:
        yield Label("📦 BACKUP PARTITION WIZARD", classes="header-title")
        
        with ScrollableContainer():
            # Warning
            with Vertical(classes="warning-box"):
                yield Label("⚠️ Ensure the source partition is UNMOUNTED for best results.")
                yield Label("Backup creates a compressed .img.gz file that can be restored later.")
            
            # Step 1: Select Partition
            with Vertical(classes="panel-box"):
                yield Label("1. Select Source Partition", classes="panel-title")
                yield Select([], id="sel-partition", prompt="Select Partition to Backup")
                yield Label("Size: Unknown", id="lbl-size", classes="size-label")

            # Step 2: Destination
            with Vertical(classes="panel-box"):
                yield Label("2. Destination File", classes="panel-title")
                yield Input(placeholder="/path/to/backup.img.gz", id="input-dest")
                yield Label("Recommended: Use .img.gz extension for compressed backups", classes="size-label")

            # Step 3: Compression
            with Vertical(classes="panel-box"):
                yield Label("3. Compression Level", classes="panel-title")
                yield Select([
                    ("Fast (Level 1)", "1"),
                    ("Balanced (Level 6)", "6"),
                    ("Maximum (Level 9)", "9"),
                ], id="sel-compression", value="6")

            # Progress
            with Vertical(classes="panel-box"):
                yield Label("4. Progress", classes="panel-title")
                yield ProgressBar(total=100, show_eta=True, id="progress-bar")
                yield Label("Ready to backup", id="lbl-status")

            # Actions
            with Horizontal(classes="action-row"):
                yield Button("🔄 Restore Mode", id="btn-restore-mode", variant="primary")
                yield Button("▶️ START BACKUP", id="btn-start", variant="success", disabled=True)

            yield Label("Operation Log:", classes="label")
            yield Log(id="log-view", highlight=True)


    def on_mount(self):
        self.refresh_partitions()
        self.is_restore_mode = False

    def refresh_partitions(self):
        parts = get_partitions()
        opts = []
        for p in parts:
            label = f"{p['name']} ({p['size']}) - {p.get('fs', 'unknown')}"
            opts.append((label, p['path']))
        
        if os.environ.get("BASELINE_MOCK"):
            opts.append(("Mock Partition (10G)", "/dev/mock_sda1"))
        
        self.query_one("#sel-partition", Select).set_options(opts)

    def on_select_changed(self, event: Select.Changed):
        if event.select.id == "sel-partition" and event.value != Select.BLANK:
            self.selected_partition = event.value
            used, total = get_backup_size_estimate(event.value)
            if total:
                size_gb = total / (1024**3)
                self.query_one("#lbl-size").update(f"Size: {size_gb:.1f} GB (estimated compressed: {size_gb/2:.1f} GB)")
            else:
                self.query_one("#lbl-size").update("Size: Unknown")
            
            # Auto-suggest destination filename
            part_name = os.path.basename(event.value)
            suggested = f"/tmp/{part_name}_backup.img.gz"
            self.query_one("#input-dest").value = suggested
            
            self.check_ready()

    def on_input_changed(self, event: Input.Changed):
        if event.input.id == "input-dest":
            self.check_ready()

    def check_ready(self):
        partition = self.query_one("#sel-partition", Select).value
        dest = self.query_one("#input-dest", Input).value.strip()
        
        is_ready = partition != Select.BLANK and len(dest) > 0
        self.query_one("#btn-start").disabled = not is_ready

    def append_log(self, message):
        self.query_one("#log-view", Log).write_line(message)

    def on_button_pressed(self, event: Button.Pressed):
        btn = event.button.id
        
        if btn == "btn-back":
            self.app.action_nav_imaging()
        elif btn == "btn-start":
            self.start_operation()
        elif btn == "btn-restore-mode":
            self.toggle_mode()

    def toggle_mode(self):
        self.is_restore_mode = not self.is_restore_mode
        btn = self.query_one("#btn-restore-mode")
        start_btn = self.query_one("#btn-start")
        
        if self.is_restore_mode:
            btn.label = "📦 Backup Mode"
            start_btn.label = "▶️ START RESTORE"
            start_btn.variant = "error"
            self.query_one("#input-dest").placeholder = "/path/to/backup.img.gz (source)"
            self.notify("Switched to RESTORE mode - source file will restore TO selected partition", severity="warning")
        else:
            btn.label = "🔄 Restore Mode"
            start_btn.label = "▶️ START BACKUP"
            start_btn.variant = "success"
            self.query_one("#input-dest").placeholder = "/path/to/backup.img.gz (destination)"
            self.notify("Switched to BACKUP mode")

    def start_operation(self):
        partition = self.query_one("#sel-partition", Select).value
        file_path = self.query_one("#input-dest", Input).value.strip()
        compression = self.query_one("#sel-compression", Select).value
        
        if self.is_restore_mode:
            self.append_log(f"--- STARTING RESTORE ---")
            self.append_log(f"Source: {file_path}")
            self.append_log(f"Target: {partition}")
            threading.Thread(target=self._run_restore, args=(file_path, partition), daemon=True).start()
        else:
            self.append_log(f"--- STARTING BACKUP ---")
            self.append_log(f"Source: {partition}")
            self.append_log(f"Destination: {file_path}")
            self.append_log(f"Compression: Level {compression}")
            threading.Thread(target=self._run_backup, args=(partition, file_path, int(compression)), daemon=True).start()
        
        self.query_one("#btn-start").disabled = True
        self.query_one("#lbl-status").update("Operation in progress...")

    def _run_backup(self, source, dest, compression):
        def progress_cb(percent, status):
            self.app.call_from_thread(self._update_progress, percent, status)
        
        success, msg = backup_partition(source, dest, compression, progress_cb)
        self.app.call_from_thread(self._finish_operation, success, msg)

    def _run_restore(self, source, dest):
        def progress_cb(percent, status):
            self.app.call_from_thread(self._update_progress, percent, status)
        
        success, msg = restore_partition(source, dest, progress_cb)
        self.app.call_from_thread(self._finish_operation, success, msg)

    def _update_progress(self, percent, status):
        self.query_one("#progress-bar").update(progress=percent)
        self.query_one("#lbl-status").update(status)
        self.append_log(status)

    def _finish_operation(self, success, msg):
        self.append_log(msg)
        self.query_one("#btn-start").disabled = False
        
        if success:
            self.notify("Operation completed successfully!", severity="success")
            self.query_one("#lbl-status").update("Complete!")
        else:
            self.notify(f"Operation failed: {msg}", severity="error")
            self.query_one("#lbl-status").update("Failed")
