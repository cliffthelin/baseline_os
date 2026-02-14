from textual.app import ComposeResult
from textual.widgets import Static, Label, Button, Collapsible
from textual.containers import Container, Vertical, Horizontal
from ui.icons import Icons
import os
import threading
from lib.gemini_client import GeminiClient
from lib.ai_context import get_system_context
from lib.hardware import get_hardware_info
from lib.boot_intel import detect_installed_os, get_boot_entries
from lib.storage import get_disks

class AIInsightPanel(Static):
    """Top panel: AI System Insight"""
    def compose(self) -> ComposeResult:
        is_mock = os.environ.get("BASELINE_MOCK")
        from ui.icons import Icons
        
        yield Label(f"{Icons.AI_BOT} AI SYSTEM INSIGHT", classes="insight-title")
        
        if is_mock:
            yield Label(
                "⚠️  CRITICAL INSIGHT: The primary Windows OS partition (nvme0n1p3) has a "
                "\"dirty bit\" set and showing 3 recent failed boot attempts in the logs related "
                "to 'NTFS.sys'. This is likely the source of your problem. A recent RAM change "
                "(32GB -> 64GB) was also detected, but passed initial memory checks.",
                classes="critical-insight"
            )
        else:
            yield Label("Scanning system state...", id="lbl-ai-status")
        
        # Removed Explain/Suggest buttons as per Zero Waste requirement
        pass

    def on_mount(self):
        # Initial check
        self.update_ai_status()
        # Poll for API key availability (e.g. after vault unlock)
        # We keep a reference to stop it once found
        self._poll_timer = self.set_interval(2.0, self.update_ai_status)

    def update_ai_status(self):
        # Check if Mock Mode
        if os.environ.get("BASELINE_MOCK"):
             return

        client = GeminiClient()
        lbl = self.query_one("#lbl-ai-status")
        
        if client.api_key:
             # Key detected.
             try:
                 current_text = str(lbl.renderable)
             except AttributeError:
                 # Fallback if renderable is not exposed or changed in Textual version
                 current_text = "Configure API Key" 
             
             # If we see ANY failure message, we MUST check status immediately
             # Check for old and new strings to be safe
             triggers = ["Configure", "Scanning", "Missing", "Locked"]
             if any(t in current_text for t in triggers):
                 if not hasattr(self, "_analysis_started"):
                     lbl.update("✅ Key Detected. Contacting Gemini...")
                     threading.Thread(target=self._fetch_insight, daemon=True).start()
                     self._analysis_started = True
                     
                     if hasattr(self, "_poll_timer"):
                         self._poll_timer.stop()
        else:
             # Key missing
             from lib.scan_tracker import ScanTracker
             from lib.persistence import is_vault_unlocked, is_vault_encrypted
             
             tracker = ScanTracker()
             stats = tracker.get_scan_stats()
             total = stats['passed'] + stats['warning'] + stats['failed']
             
             status_msg = ""
             if is_vault_encrypted():
                 if not is_vault_unlocked():
                     status_msg = "[bold yellow]Vault Locked.[/] Unlock in Settings/Terminal."
                 else:
                     status_msg = "[bold orange]Vault Unlocked - Key Empty.[/] Save API Key in Settings."
             else:
                 status_msg = "[bold yellow]API Key Not Configured.[/] Configure in Settings."

             if total == 0:
                  lbl.update(f"✅ SCAN REQUIRED: Hardware valid.\n{status_msg}")
             else:
                  lbl.update(f"✅ SCAN COMPLETE: {stats['passed']} OK, {stats['failed']} Fail.\n{status_msg}")
             
             lbl.set_classes("status-good")
             if hasattr(self, "_analysis_started"):
                 del self._analysis_started

    def _fetch_insight(self):
        ctx = get_system_context()
        client = GeminiClient()
        prompt = f"Analyze this system context and provide a 1-sentence status summary and 1 critical alert if any issue is found:\n{ctx}"
        
        resp = client.generate_content(prompt)
        self.app.call_from_thread(self._update_insight, resp)

    def _update_insight(self, text):
        from lib.scan_tracker import ScanTracker
        tracker = ScanTracker()
        
        text_lower = text.lower()
        if "critical" in text_lower or "failure" in text_lower or "error" in text_lower:
             tracker.increment_scan("failed")
        elif "warning" in text_lower or "attention" in text_lower:
             tracker.increment_scan("warning")
        else:
             tracker.increment_scan("passed")
             
        self.query_one("#lbl-ai-status").update(f"🤖 GEMINI INSIGHT: {text}")

    def on_button_pressed(self, event: Button.Pressed):
        from lib.gemini_client import GeminiClient
        from lib.diagnose import LocalAdviceEngine
        from lib.scan_tracker import ScanTracker
        
        client = GeminiClient()
        btn_id = event.button.id
        
        if btn_id == "btn-explain" or btn_id == "btn-suggest":
            if client.api_key:
                # Direct to AI Chat for complex analysis
                self.app.action_nav_chat()
                self.notify("Consulting AI for detailed analysis...")
            else:
                # Fallback to local rule engine
                tracker = ScanTracker()
                issues = tracker.get_journal()
                
                if not issues:
                    self.notify("No issues detected to explain.")
                    return
                
                # Pick the most severe issue
                top_issue = issues[0] # Journal is typically already sorted by timestamp/severity
                engine = LocalAdviceEngine()
                # Try to find a rule match by parsing the issue message
                # This is a bit heuristic since issue messages are strings
                advice = {"explanation": "Local analysis inconclusive.", "suggestion": "Consult logs for more info."}
                
                for key in engine.RULES.keys():
                    if key in top_issue['message']:
                        status = "FAIL" if top_issue['type'] == "ERROR" else "WARN"
                        advice = engine.get_advice(key, status, top_issue['message'])
                        break
                
                if btn_id == "btn-explain":
                    self.app.push_screen(
                        # Simple modal placeholder for now
                        # In production we'd use a dedicated AdviceScreen
                        # (Passing title and content for a default prompt)
                        "help"
                    )
                    self.notify(f"EXPLAIN: {advice['explanation']}")
                else:
                    self.notify(f"SUGGESTION: {advice['suggestion']}")


class SystemInfoPanel(Static):
    """Expanded panel: Full System Information"""
    def compose(self) -> ComposeResult:
        from ui.icons import Icons
        from ui.widgets.hardware_tree import HardwareTree
        
        yield Label(f"{Icons.SPY} SYSTEM INFORMATION", classes="insight-title")
        with Horizontal(classes="sub-action-bar"):
             yield Button("Refresh", id="btn-hw-refresh")
             yield Button("Copy Full Report", id="btn-hw-copy")
        
        # New Tree-based view
        yield HardwareTree(id="hw-tree")

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "btn-hw-refresh":
            self.query_one("#hw-tree").refresh_hardware_info()
            self.app.notify("System information refreshed.")
        elif event.button.id == "btn-hw-copy":
            try:
                from lib.persistence import get_log_dir
                import subprocess
                
                report_path = get_log_dir() / "full_system_report.json"
                
                # Capture lshw json
                # This matches the source of truth of the tree
                result = subprocess.run(["lshw", "-json"], capture_output=True, text=True)
                if result.returncode == 0:
                    with open(report_path, "w") as f:
                        f.write(result.stdout)
                    self.app.notify(f"Report saved to {report_path}")
                else:
                    self.app.notify("Failed to generate report (lshw error)", severity="error")
                    
            except Exception as e:
                self.app.notify(f"Failed to save report: {e}", severity="error")

class BootIntelPanel(Static):
    """Bottom Right: Boot Intelligence"""
    def compose(self) -> ComposeResult:
        from ui.icons import Icons
        yield Label(f"{Icons.BOOT_DISK} BOOT INTELLIGENCE", classes="insight-title")
        yield Vertical(id="boot-info-container")

    def on_mount(self):
        self.refresh_boot()

    def refresh_boot(self):
        container = self.query_one("#boot-info-container")
        container.remove_children()
        
        # OS Detection
        container.mount(Label("Detected Operating Systems:", classes="section-sub"))
        os_list = detect_installed_os()
        for item in os_list:
            from ui.icons import Icons
            icon = Icons.OS_WIN if item['type'] == 'win' else Icons.OS_LINUX
            container.mount(Label(f"{icon} {item['name']} (via {item['source']})", classes="os-item"))
            
        # EFI Entries
        container.mount(Label("\nEFI Boot Entries:", classes="section-sub"))
        entries = get_boot_entries()
        if entries:
            for e in entries[:5]: # Top 5
                marker = "✅" if e['active'] else "❌"
                
                # Build detail string to distinguish duplicates
                details = []
                if e.get("partition"):
                    p_info = f"P{e['partition']}"
                    if e.get("guid"):
                        p_info += f":{e['guid']}"
                    details.append(p_info)
                
                if e.get("path"):
                    # Show just the filename for brevity
                    filename = e['path'].split("\\")[-1]
                    details.append(filename)
                
                detail_str = f" [dim][{', '.join(details)}][/]" if details else ""
                container.mount(Label(f"{marker} {e['label']}{detail_str}", classes="efi-item"))
        else:
            container.mount(Label("[dim]No EFI entries found (Legacy Mode?)[/]", classes="status-warn"))

from textual.widgets import TabbedContent, TabPane

class DashboardOverview(Static):
    """Enriched overview pane for the dashboard - Bare Metal Hardware Detection"""
    def compose(self) -> ComposeResult:
        from ui.icons import Icons
        yield Label(f"{Icons.ROCKET} SYSTEM STATUS OVERVIEW", classes="section-sub")
        with Vertical(id="overview-stats"):
            yield Label("⏳ Loading hardware info...", id="lbl-loading")

    def on_mount(self):
        import threading
        threading.Thread(target=self._load_hardware_info, daemon=True).start()

    def _load_hardware_info(self):
        """Load hardware info in background thread."""
        import socket
        import os
        from lib.hardware import detect_hardware_changes
        
        info = get_hardware_info()
        
        # Detect hardware changes
        hw_changes = detect_hardware_changes(info)
        
        # Extract ALL info from inxi with proper fallbacks
        data = {
            "hostname": self._get_hostname(info, socket.gethostname()),
            "distro": self._get_distro(info),
            "kernel": self._get_kernel(info),
            "uptime": self._get_uptime_real(),  # Real uptime from /proc
            "machine": self._get_machine(info),
            "cpu": self._get_cpu(info),
            "gpu": self._get_gpu(info),
            "ram": self._get_ram(info),
            "disks": self._get_disk_summary(info),
            "network": self._get_network(info),
            "sensors": self._get_sensors(info),
            "hw_changes": hw_changes,  # Hardware change detection results
        }
        
        self.call_from_thread(self._render_overview, data)

    def _render_overview(self, data: dict):
        """Render the hardware overview."""
        container = self.query_one("#overview-stats")
        container.remove_children()
        
        # Hardware Change Alert (if any)
        hw_changes = data.get("hw_changes", {})
        if hw_changes.get("has_changes"):
            severity = hw_changes.get("severity", "info")
            changes = hw_changes.get("changes", [])
            
            if severity == "critical":
                container.mount(Label(f"🔴 [bold red]HARDWARE CHANGE DETECTED[/]"))
            elif severity == "warning":
                container.mount(Label(f"🟡 [bold yellow]Hardware change detected[/]"))
            else:
                container.mount(Label(f"🔵 [bold blue]Hardware change detected[/]"))
            
            # Show top 3 changes
            for change in changes[:3]:
                component = change.get("component", "")
                new_val = change.get("new", "")[:40]
                container.mount(Label(f"   • {component}: {new_val}"))
            
            # Boot recommendations
            recs = hw_changes.get("boot_recommendations", [])
            if recs:
                container.mount(Label("[dim]Recommendations:[/]"))
                for rec in recs[:2]:  # Top 2 recommendations
                    container.mount(Label(f"   {rec}"))
            
            container.mount(Label(""))
        elif hw_changes.get("first_boot"):
            container.mount(Label("🆕 [bold green]First boot - hardware profile saved[/]"))
            container.mount(Label(""))
        
        # System Identity
        container.mount(Label(f"🖥️  Hostname:  [bold blue]{data['hostname']}[/]"))
        container.mount(Label(f"🐧 Distro:    [bold white]{data['distro']}[/]"))
        container.mount(Label(f"🔧 Kernel:    [bold cyan]{data['kernel']}[/]"))
        container.mount(Label(f"⏱️  Uptime:    [bold yellow]{data['uptime']}[/]"))
        container.mount(Label(""))
        
        # Hardware
        container.mount(Label(f"{Icons.TERMINAL} Machine:   [dim]{data['machine']}[/]"))
        container.mount(Label(f"{Icons.CHIP} CPU:       [dim]{data['cpu']}[/]"))
        container.mount(Label(f"{Icons.GPU} GPU:       [dim]{data['gpu']}[/]"))
        container.mount(Label(f"{Icons.RAM} RAM:       [dim]{data['ram']}[/]"))
        container.mount(Label(""))
        
        # Storage & Network
        container.mount(Label(f"{Icons.DISKS} Storage:   [dim]{data['disks']}[/]"))
        container.mount(Label(f"{Icons.NETWORK} Network:   [dim]{data['network']}[/]"))
        
        # Sensors if available
        if data['sensors'] and data['sensors'] != "N/A":
            container.mount(Label(f"{Icons.THERMOMETER}  Sensors:   [dim]{data['sensors']}[/]"))

    def _get_uptime_real(self) -> str:
        """Get real uptime from /proc/uptime - most accurate method."""
        try:
            with open("/proc/uptime", "r") as f:
                uptime_seconds = float(f.read().split()[0])
            
            days = int(uptime_seconds // 86400)
            hours = int((uptime_seconds % 86400) // 3600)
            minutes = int((uptime_seconds % 3600) // 60)
            
            parts = []
            if days > 0:
                parts.append(f"{days}d")
            if hours > 0:
                parts.append(f"{hours}h")
            parts.append(f"{minutes}m")
            
            return " ".join(parts)
        except:
            return "Unknown"

    def _get_hostname(self, info: dict, fallback: str) -> str:
        """Extract hostname from inxi or use fallback."""
        system = info.get("System", {})
        if isinstance(system, list):
            system = system[0] if system else {}
        return system.get("Host", system.get("host", fallback))

    def _get_distro(self, info: dict) -> str:
        """Extract distro info."""
        system = info.get("System", {})
        if isinstance(system, list):
            system = system[0] if system else {}
        distro = system.get("Distro", system.get("distro", "Unknown Linux"))
        # Clean up long distro strings
        if len(str(distro)) > 50:
            distro = str(distro)[:50] + "..."
        return str(distro)

    def _get_kernel(self, info: dict) -> str:
        """Extract kernel version."""
        system = info.get("System", {})
        if isinstance(system, list):
            system = system[0] if system else {}
        kernel = system.get("Kernel", system.get("kernel", ""))
        if not kernel:
            import os
            kernel = os.uname().release
        return str(kernel)

    def _get_machine(self, info: dict) -> str:
        """Extract machine/motherboard info from inxi."""
        machine = info.get("Machine", {})
        if isinstance(machine, list):
            machine = machine[0] if machine else {}
        
        # Try various inxi keys
        vendor = machine.get("System", machine.get("Mobo", machine.get("Type", "")))
        product = machine.get("product", machine.get("Product", ""))
        model = machine.get("model", machine.get("Model", ""))
        
        if product:
            return f"{vendor} {product}".strip()
        elif model:
            return f"{vendor} {model}".strip()
        elif vendor:
            return str(vendor)
        return "Generic PC"

    def _get_cpu(self, info: dict) -> str:
        """Extract CPU info from inxi."""
        cpu = info.get("CPU", {})
        if isinstance(cpu, list):
            cpu = cpu[0] if cpu else {}
        
        # Try various inxi output formats
        model = cpu.get("Info", cpu.get("model", cpu.get("Model", "")))
        
        # If model is a dict (inxi format), extract the actual model name
        if isinstance(model, dict):
            model = model.get("model", str(model))
        
        if not model:
            # Fallback to /proc/cpuinfo
            try:
                with open("/proc/cpuinfo", "r") as f:
                    for line in f:
                        if "model name" in line.lower():
                            model = line.split(":")[1].strip()
                            break
            except:
                model = "Unknown CPU"
        
        # Clean up long CPU strings
        model = str(model)
        if len(model) > 60:
            model = model[:60] + "..."
        return model

    def _get_gpu(self, info: dict) -> str:
        """Extract GPU info from inxi."""
        graphics = info.get("Graphics", {})
        if isinstance(graphics, list):
            graphics = graphics[0] if graphics else {}
        
        # Try to find device info
        device = graphics.get("Device-1", graphics.get("device", graphics.get("Device", {})))
        if isinstance(device, dict):
            return device.get("driver", device.get("model", str(device)))
        elif device:
            return str(device)
        
        # Fallback to lspci
        try:
            import subprocess
            result = subprocess.run(
                ["lspci", "-nn"],
                capture_output=True,
                text=True,
                timeout=5
            )
            for line in result.stdout.splitlines():
                if "VGA" in line or "3D" in line:
                    # Extract just the device name
                    parts = line.split(":")
                    if len(parts) >= 3:
                        return parts[2].strip()[:50]
        except:
            pass
        
        return "N/A"

    def _get_ram(self, info: dict) -> str:
        """Extract RAM info from inxi or /proc/meminfo."""
        memory = info.get("Memory", {})
        if isinstance(memory, list):
            memory = memory[0] if memory else {}
        
        ram = memory.get("RAM", memory.get("ram", ""))
        if ram:
            return str(ram)
        
        # Fallback to /proc/meminfo
        try:
            with open("/proc/meminfo", "r") as f:
                content = f.read()
            
            total = 0
            avail = 0
            for line in content.splitlines():
                if line.startswith("MemTotal:"):
                    total = int(line.split()[1]) // 1024  # KB to MB
                elif line.startswith("MemAvailable:"):
                    avail = int(line.split()[1]) // 1024
            
            used = total - avail
            total_gb = total / 1024
            used_gb = used / 1024
            pct = (used / total * 100) if total > 0 else 0
            
            return f"{used_gb:.1f} / {total_gb:.1f} GiB ({pct:.1f}%)"
        except:
            return "Unknown"

    def _get_disk_summary(self, info: dict) -> str:
        """Get disk summary with health status."""
        drives = info.get("Drives", [])
        if not drives:
            # Fallback to lsblk
            try:
                import subprocess
                result = subprocess.run(
                    ["lsblk", "-d", "-o", "NAME,SIZE,TYPE", "--noheadings"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                disks = []
                for line in result.stdout.splitlines():
                    parts = line.split()
                    if len(parts) >= 2 and parts[2] == "disk":
                        disks.append(f"{parts[0]} ({parts[1]})")
                if disks:
                    return ", ".join(disks[:3])  # First 3 disks
            except:
                pass
            return "No drives detected"
        
        # Summarize from inxi drives
        summaries = []
        for drive in drives[:3]:  # First 3 drives
            if isinstance(drive, dict):
                name = drive.get("name", drive.get("ID", "disk"))
                size = drive.get("size", drive.get("Size", ""))
                health = drive.get("smart", drive.get("SMART", ""))
                
                # Clean name
                if "/" in str(name):
                    name = name.split("/")[-1]
                
                if health and "pass" in str(health).lower():
                    summaries.append(f"{name} ({size}) ✅")
                elif health:
                    summaries.append(f"{name} ({size}) ⚠️")
                else:
                    summaries.append(f"{name} ({size})")
        
        return ", ".join(summaries) if summaries else "No drives detected"

    def _get_network(self, info: dict) -> str:
        """Get network interface summary."""
        network = info.get("Network", {})
        if isinstance(network, list):
            network = network[0] if network else {}
        
        # Try to find active interface
        device = network.get("Device-1", network.get("IF-1", ""))
        if device:
            return str(device)[:50]
        
        # Fallback: check for active interfaces
        try:
            import subprocess
            result = subprocess.run(
                ["ip", "-o", "link", "show", "up"],
                capture_output=True,
                text=True,
                timeout=5
            )
            ifaces = []
            for line in result.stdout.splitlines():
                parts = line.split(":")
                if len(parts) >= 2:
                    iface = parts[1].strip().split("@")[0]
                    if iface not in ["lo"]:
                        ifaces.append(iface)
            if ifaces:
                return ", ".join(ifaces[:3])
        except:
            pass
        
        return "No active interfaces"

    def _get_sensors(self, info: dict) -> str:
        """Get sensor readings."""
        sensors = info.get("Sensors", {})
        if isinstance(sensors, list):
            sensors = sensors[0] if sensors else {}
        
        if not sensors:
            # Try sensors command
            try:
                import subprocess
                result = subprocess.run(
                    ["sensors"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                for line in result.stdout.splitlines():
                    if "Core 0" in line or "CPU" in line:
                        parts = line.split(":")
                        if len(parts) >= 2:
                            temp = parts[1].strip().split()[0]
                            return f"CPU: {temp}"
            except:
                pass
            return "N/A"
        
        parts = []
        if sensors.get("CPU"):
            parts.append(f"CPU: {sensors['CPU']}")
        if sensors.get("GPU"):
            parts.append(f"GPU: {sensors['GPU']}")
        
        return ", ".join(parts) if parts else "N/A"

class Dashboard(Static):
    def compose(self) -> ComposeResult:
        with Vertical():
            with TabbedContent():
                with TabPane("Overview"):
                    yield DashboardOverview()
                with TabPane("System Information"):
                    yield SystemInfoPanel()
                with TabPane("Boot Intelligence"):
                    yield BootIntelPanel()
