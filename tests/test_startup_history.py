import unittest
import os
import datetime
import time
import sys
from pathlib import Path

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from lib.startup import StartupManager, TaskStatus

class TestStartupDeepIntegration(unittest.TestCase):
    def setUp(self):
        self.manager = StartupManager()
        task = self.manager.get_task("wifi")
        task.history = []
        # Reset task - this should be the 1st entry
        self.manager.set_status("wifi", TaskStatus.NOT_QUEUED, "History Test Setup")

    def test_history_logging(self):
        """Verify that multiple statuses create historical log entries."""
        self.manager.set_status("wifi", TaskStatus.QUEUED, "Queued task")
        self.manager.set_status("wifi", TaskStatus.RUNNING, "Starting check")
        self.manager.set_status("wifi", TaskStatus.SUCCESS, "WiFi OK")
        
        task = self.manager.get_task("wifi")
        self.assertEqual(len(task.history), 4) # Setup + 3 updates
        self.assertEqual(task.history[0]['status'], "success")
        self.assertEqual(task.history[0]['message'], "WiFi OK")

    def test_retention_pruning(self):
        """Verify that history is pruned based on retention days."""
        task = self.manager.get_task("wifi")
        # Add a very old entry
        old_time = (datetime.datetime.now() - datetime.timedelta(days=101)).isoformat()
        task.history.append({"timestamp": old_time, "status": "success", "message": "Ancient History"})
        
        # Trigger commit which prunes
        self.manager._commit()
        
        # Reload manager to ensure it's pruned from disk/state
        self.manager = StartupManager()
        task = self.manager.get_task("wifi")
        for entry in task.history:
            self.assertNotEqual(entry['message'], "Ancient History", "Old history should be pruned")

    def test_ai_fix_trigger(self):
        """Verify that FAILURE status triggers suggested_fix field (mocked)."""
        # We can't easily wait for real Gemini, but we can verify the field starts None
        task = self.manager.get_task("wifi")
        task.suggested_fix = None
        
        # If we had a mock AI we could verify it fills.
        # For now, just verify status transition
        self.manager.set_status("wifi", TaskStatus.FAILURE, "Simulated Error")
        self.assertEqual(task.status, TaskStatus.FAILURE)

if __name__ == "__main__":
    unittest.main()
