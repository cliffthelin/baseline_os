import unittest
import os
import shutil
from pathlib import Path
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from lib.persistence import get_public_vault_root, set_public_vault_config, PUBLIC_POINTER_FILE

class TestPublicVault(unittest.TestCase):
    def setUp(self):
        # Backup existing pointer if any
        self.pointer_backup = None
        if PUBLIC_POINTER_FILE.exists():
            self.pointer_backup = PUBLIC_POINTER_FILE.read_text()
            PUBLIC_POINTER_FILE.unlink()
            
    def tearDown(self):
        # Restore pointer
        if PUBLIC_POINTER_FILE.exists():
            PUBLIC_POINTER_FILE.unlink()
        if self.pointer_backup:
            PUBLIC_POINTER_FILE.write_text(self.pointer_backup)
            
    def test_default_public_vault(self):
        """Verify fallback to project docs or system fallback."""
        root = get_public_vault_root()
        self.assertIsNotNone(root)
        self.assertTrue(os.path.exists(root))
        # Should contain at least some .md files if it's the project docs
        if "docs" in str(root):
             md_files = list(Path(root).glob("*.md"))
             self.assertGreater(len(md_files), 0, "Default public vault should contain .md files")

    def test_redirection(self):
        """Verify redirecting the public vault works."""
        temp_vault = Path("/tmp/test_public_vault_dir")
        temp_vault.mkdir(parents=True, exist_ok=True)
        (temp_vault / "manual.md").touch()
        
        try:
            set_public_vault_config(str(temp_vault))
            root = get_public_vault_root()
            self.assertEqual(str(root), str(temp_vault))
            self.assertTrue((root / "manual.md").exists())
        finally:
            if temp_vault.exists():
                shutil.rmtree(temp_vault)

if __name__ == "__main__":
    unittest.main()
