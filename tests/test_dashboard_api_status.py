import pytest
import os
from textual.app import App
from unittest.mock import MagicMock, patch
from ui.screens.dashboard import AIInsightPanel

@pytest.mark.asyncio
async def test_dashboard_api_status_messages():
    """Verify Dashboard reports correct status for API Key / Vault state."""
    
    # Force Mock Mode OFF by modifying env directly
    # This is more reliable than patch.dict in some async contexts
    old_mock = os.environ.get("BASELINE_MOCK")
    os.environ["BASELINE_MOCK"] = ""
    
    def get_label_text(lbl):
        # Robust text extraction for Textual versions
        try:
            return str(lbl.renderable)
        except AttributeError:
             pass
        try:
            return str(lbl._renderable)
        except AttributeError:
             pass
        try:
            return str(lbl.render())
        except:
            return ""

    try:
        # 1. Test: Vault Locked -> "Vault Locked" message
        with patch("ui.screens.dashboard.GeminiClient") as MockClient, \
             patch("lib.persistence.is_vault_unlocked", return_value=False), \
             patch("lib.persistence.is_vault_encrypted", return_value=True), \
             patch("lib.scan_tracker.ScanTracker") as MockTracker:
             
            # Setup Client to have NO key
            mock_client_instance = MockClient.return_value
            mock_client_instance.api_key = None
            
            # Setup Tracker to return some stats so we don't hit "SCAN REQUIRED" only
            mock_tracker_instance = MockTracker.return_value
            mock_tracker_instance.get_scan_stats.return_value = {'passed': 5, 'failed': 0, 'warning': 0}
            
            app = App()
            panel = AIInsightPanel()
            app.install_screen(panel, "panel")
            
            async with app.run_test() as pilot:
                 await app.mount(panel)
                 await pilot.pause(0.1) 
                 
                 lbl = panel.query_one("#lbl-ai-status")
                 text = get_label_text(lbl)
                 
                 assert "Vault Locked" in text
                 assert "Unlock in Settings" in text

        # 2. Test: Vault Unlocked but No Key -> "API Key Missing"
        with patch("ui.screens.dashboard.GeminiClient") as MockClient, \
             patch("lib.persistence.is_vault_unlocked", return_value=True), \
             patch("lib.persistence.is_vault_encrypted", return_value=True), \
             patch("lib.scan_tracker.ScanTracker") as MockTracker:
             
            mock_client_instance = MockClient.return_value
            mock_client_instance.api_key = None
            
            mock_tracker_instance = MockTracker.return_value
            mock_tracker_instance.get_scan_stats.return_value = {'passed': 5, 'failed': 0, 'warning': 0}
            
            app = App()
            panel = AIInsightPanel()
            
            async with app.run_test() as pilot:
                 await app.mount(panel)
                 await pilot.pause(0.1)
                 
                 lbl = panel.query_one("#lbl-ai-status")
                 text = get_label_text(lbl)
                 
                 assert "API Key Missing" in text
                 assert "Configure in Settings" in text

        # 3. Test: Transition: Key Missing -> Key Present
        with patch("ui.screens.dashboard.GeminiClient") as MockClient, \
             patch("ui.screens.dashboard.threading.Thread") as MockThread: 
             
            # Start with NO key
            mock_client_instance = MockClient.return_value
            mock_client_instance.api_key = None
            
            app = App()
            panel = AIInsightPanel()
            
            async with app.run_test() as pilot:
                 await app.mount(panel)
                 await pilot.pause(0.1)
                 
                 # Verify Missing
                 lbl = panel.query_one("#lbl-ai-status")
                 text = get_label_text(lbl)
                 assert "API Key Missing" in text
                 
                 # Now simulate Key appearing (e.g. user saved it)
                 mock_client_instance.api_key = "fake_key_123"
                 
                 # Trigger update (normally via timer)
                 panel.update_ai_status()
                 await pilot.pause(0.1)
                 
                 text_new = get_label_text(lbl)
                 assert "Key Detected" in text_new

    finally:
        # Restore Env
        if old_mock is None:
            if "BASELINE_MOCK" in os.environ:
                del os.environ["BASELINE_MOCK"]
        else:
            os.environ["BASELINE_MOCK"] = old_mock
