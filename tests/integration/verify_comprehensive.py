import sys
import os
import unittest
from unittest.mock import MagicMock, patch

# Ensure src is in path
sys.path.append("/home/cane/Projects/BASELINE_OS/src")

# ----------------- MOCK ENVIRONMENT -----------------
# We must mock Textual and system calls locally to run headless in this env

sys.modules["textual"] = MagicMock()
sys.modules["textual.app"] = MagicMock()
sys.modules["textual.widgets"] = MagicMock()
sys.modules["textual.containers"] = MagicMock()
sys.modules["textual.screen"] = MagicMock()
sys.modules["textual.binding"] = MagicMock()
sys.modules["textual.message"] = MagicMock()

# Mock specific classes used in inheritance
class MockScreen:
    CSS = ""
    BINDINGS = []
    def compose(self): yield
    def on_mount(self): pass

sys.modules["textual.screen"].Screen = MockScreen
sys.modules["textual.screen"].ModalScreen = MockScreen

# Mock App
class MockApp:
    def install_screen(self, screen, name): pass
    def push_screen(self, screen): pass
    def switch_content(self, screen): pass
    def run_native_tool(self, cmd, title): pass

# Patch UI imports to avoid runtime errors
with patch.dict(sys.modules, {
    "ui.screens.files": MagicMock(),  # Files often has complex deps
    "lib.hardware": MagicMock(),      # Mock hardware lib
    "lib.boot_intel": MagicMock(),    # Mock boot intel lib
    "lib.storage": MagicMock(),       # Mock storage lib
}):
    # Import Libraries
    from lib.boot_tracker import BootTracker
    from lib.secrets_store import SecretsStore
    from lib.gemini_client import GeminiClient
    
    # Import Screens (These will use the mocks)
    try:
        from ui.screens.dashboard import Dashboard as DashboardScreen
        from ui.screens.connectivity import ConnectivityScreen
        from ui.screens.disks import DiskManagementScreen
        from ui.screens.boot_manage import BootManagementScreen
        from ui.screens.diagnostics import DiagnosticsScreen
        from ui.screens.imaging import ImagingScreen
        from ui.screens.settings import SettingsScreen
        from ui.screens.terminal import TerminalScreen
    except ImportError as e:
        print(f"CRITICAL IMPORT ERROR: {e}")
        sys.exit(1)


class TestBaselineOS(unittest.TestCase):
    
    def setUp(self):
        self.app = MockApp()

    # --- LIBRARY TESTS ---
    
    def test_boot_tracker(self):
        print("Testing BootTracker...")
        # Mock os.makedirs and open to prevent permission error
        with patch("os.makedirs"), patch("builtins.open", unittest.mock.mock_open(read_data='[]')):
            tracker = BootTracker()
            tracker.log_attempt("TestOS", "Normal", "None")
            self.assertEqual(len(tracker.history), 1)
            print("  ✅ Log attempt success")

    def test_secrets_store(self):
        print("Testing SecretsStore...")
        store = SecretsStore()
        # Mocking openssl calls would be complex, just testing class structure
        self.assertTrue(hasattr(store, "set"))
        self.assertTrue(hasattr(store, "get"))
        self.assertTrue(hasattr(store, "unlock"))
        print("  ✅ Method capabilities check passed")

    def test_gemini_client(self):
        print("Testing GeminiClient...")
        client = GeminiClient(api_key="test_key")
        self.assertEqual(client.api_key, "test_key")
        print("  ✅ Client initialization success")

    # --- SCREEN INSTANTIATION TESTS ---
    
    def _test_screen(self, screen_class, name):
        print(f"Testing {name}...")
        try:
            screen = screen_class()
            screen.app = self.app
            # Trigger compose generator
            list(screen.compose())
            print(f"  ✅ {name} instantiates and composes")
        except Exception as e:
            self.fail(f"❌ {name} Failed: {e}")

    def test_screens(self):
        self._test_screen(DashboardScreen, "DashboardScreen")
        self._test_screen(ConnectivityScreen, "ConnectivityScreen")
        self._test_screen(DiskManagementScreen, "DiskManagementScreen")
        self._test_screen(BootManagementScreen, "BootManagementScreen")
        self._test_screen(DiagnosticsScreen, "DiagnosticsScreen")
        self._test_screen(ImagingScreen, "ImagingScreen")
        self._test_screen(SettingsScreen, "SettingsScreen")
        self._test_screen(TerminalScreen, "TerminalScreen")

if __name__ == '__main__':
    print("=== BASELINE OS AUTOMATED VERIFICATION ===")
    unittest.main(verbosity=0)
