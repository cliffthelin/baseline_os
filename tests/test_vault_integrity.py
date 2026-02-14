import unittest
import os
from pathlib import Path
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from lib.persistence import get_vault_root, is_vault_encrypted

class TestVaultIntegrity(unittest.TestCase):
    def test_vault_accessible(self):
        """Verify the vault root is reachable and writable."""
        root = get_vault_root()
        self.assertIsNotNone(root, "Vault root should not be None")
        
        # Test existence
        self.assertTrue(os.path.exists(root), f"Vault root {root} should exist")
        
        # Test write access
        test_file = Path(root) / ".integrity_test"
        try:
            test_file.touch()
            self.assertTrue(test_file.exists(), "Should be able to create a test file in vault")
            test_file.unlink()
        except Exception as e:
            self.fail(f"Vault write test failed: {e}")

    def test_config_structure(self):
        """Verify critical config subdirectories exist or can be created."""
        root = get_vault_root()
        config_dir = Path(root) / "config" / "baseline_os"
        
        # Ensure it exists
        os.makedirs(config_dir, exist_ok=True)
        self.assertTrue(config_dir.exists(), "Config directory should exist")

if __name__ == "__main__":
    unittest.main()
