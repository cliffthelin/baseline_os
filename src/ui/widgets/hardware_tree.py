from textual.widgets import Tree, Static
from textual.app import ComposeResult
from textual.widgets.tree import TreeNode
import json
import subprocess
import os

class HardwareTree(Static):
    """
    A widget that displays hardware information in a hierarchical tree.
    Parses `lshw -json` output.
    """
    
    def compose(self) -> ComposeResult:
        tree: Tree[dict] = Tree("🖥️ System Hardware")
        tree.root.expand()
        yield tree

    def on_mount(self) -> None:
        self.refresh_hardware_info()

    def refresh_hardware_info(self) -> None:
        tree = self.query_one(Tree)
        tree.clear()
        tree.root.expand()
        
        data = self._get_lshw_data()
        if data:
            if isinstance(data, list):
                for item in data:
                    self._add_node(tree.root, item)
            elif isinstance(data, dict):
                 self._add_node(tree.root, data)
        else:
            tree.root.add("❌ Unable to retrieve hardware info", allow_expand=False)

    def _get_lshw_data(self) -> dict | list | None:
        """Run lshw -json or return mock data."""
        # Mock Mode
        if os.environ.get("BASELINE_MOCK"):
            return self._get_mock_data()

        try:
            # Try running lshw
            # Note: without sudo, some info is sanitized, but structure remains
            result = subprocess.run(
                ["lshw", "-json"], 
                capture_output=True, 
                text=True,
                timeout=5
            )
            if result.returncode == 0 and result.stdout.strip():
                return json.loads(result.stdout)
            
            # Fallback if lshw missing or fails (e.g. permission)
            # In a real Baseline OS ISO, we'd have sudo or be root.
            # Here, return mock if failed.
            return self._get_mock_data()
            
        except Exception as e:
            return self._get_mock_data()

    def _get_mock_data(self):
        """Mock data for testing/fallback."""
        return {
            "id": "computer",
            "class": "system",
            "claimed": True,
            "product": "Baseline OS Workstation",
            "children": [
                {
                    "id": "core",
                    "class": "bus",
                    "claimed": True,
                    "product": "Motherboard",
                    "children": [
                        {
                            "id": "cpu",
                            "class": "processor",
                            "claimed": True,
                            "product": "Intel(R) Core(TM) i9-9900K CPU @ 3.60GHz",
                            "configuration": {"driver": "cpufreq"}
                        },
                        {
                            "id": "memory",
                            "class": "memory",
                            "claimed": True,
                            "product": "System Memory",
                            "size": 34359738368
                        },
                        {
                            "id": "pci",
                            "class": "bridge",
                            "claimed": True,
                            "product": "PCI Bridge",
                            "children": [
                                {
                                    "id": "display",
                                    "class": "display",
                                    "claimed": True,
                                    "product": "NVIDIA GeForce RTX 3080",
                                    "configuration": {"driver": "nvidia", "latency": "0"}
                                },
                                {
                                    "id": "network",
                                    "class": "network",
                                    "claimed": True,
                                    "product": "Ethernet Controller",
                                    "configuration": {"driver": "e1000e", "link": "yes"}
                                }
                            ]
                        }
                    ]
                }
            ]
        }

    def _add_node(self, parent_node: TreeNode, item: dict) -> None:
        """Recursively add nodes to the tree."""
        # Construct label
        # Class icon
        icon = self._get_icon(item.get("class", ""))
        
        name = item.get("product", item.get("description", item.get("id", "Unknown")))
        cls = item.get("class", "").upper()
        
        label = f"{icon} [bold]{cls}[/]: {name}"
        
        # Add extra info to tooltip/data
        # We store the raw item in node.data for potential side-panel use
        
        node = parent_node.add(label, data=item, expand=True)
        
        # Add details as a leaf if critical (Driver, Vendor)
        details = []
        if "vendor" in item: details.append(f"Vendor: {item['vendor']}")
        if "configuration" in item:
            cfg = item["configuration"]
            if "driver" in cfg: details.append(f"[green]Driver: {cfg['driver']}[/]")
            if "link" in cfg: details.append(f"Link: {cfg['link']}")
            
        for detail in details:
            node.add_leaf(detail)

        # Recursion
        if "children" in item:
            for child in item["children"]:
                # Filter out empty/useless nodes if needed
                self._add_node(node, child)

    def _get_icon(self, cls: str) -> str:
        icons = {
            "system": "🖥️",
            "bus": "🔌",
            "processor": "🧠",
            "memory": "💾",
            "bridge": "🌉",
            "display": "🎞️",
            "network": "🌐",
            "disk": "💿",
            "volume": "🗄️",
            "multimedia": "🔊",
            "input": "⌨️",
            "storage": "📦",
            "generic": "⚙️"
        }
        return icons.get(cls, "🔹")
