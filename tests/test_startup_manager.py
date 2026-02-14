import unittest
import os
import shutil
import time
from pathlib import Path
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from lib.startup import StartupManager, TaskStatus

class TestStartupManager(unittest.TestCase):
    def setUp(self):
        # Reset singleton/state for tests if necessary
        # StartupManager is a singleton, so we'll just interact with it
        self.manager = StartupManager()
        for tid in self.manager.tasks:
            self.manager.set_status(tid, TaskStatus.NOT_QUEUED, "Test Reset")

    def test_task_transition(self):
        """Verify task status updates correctly."""
        self.manager.set_status("ai", TaskStatus.QUEUED, "Waiting...")
        task = self.manager.get_task("ai")
        self.assertEqual(task.status, TaskStatus.QUEUED)
        self.assertEqual(task.result_message, "Waiting...")

    def test_run_logic(self):
        """Verify run_all triggers background execution."""
        self.manager.run_all()
        # Give it a tiny bit of time to start threads
        time.sleep(0.1)
        
        # Check that at least one is in Queued, Running, or Success
        task = self.manager.get_task("ai")
        self.assertIn(task.status, [TaskStatus.QUEUED, TaskStatus.RUNNING, TaskStatus.SUCCESS])

    def test_persistence(self):
        """Verify state is saved to disk."""
        self.manager.set_status("disks", TaskStatus.SUCCESS, "Disk Check OK")
        
        # Manually load the state to check persistence
        from lib.persistence import load_state
        data = load_state("startup_registry.json")
        self.assertEqual(data["disks"]["status"], "success")

if __name__ == "__main__":
    unittest.main()
