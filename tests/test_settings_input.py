import os
import pytest
from textual.app import App, ComposeResult
from textual.widgets import Input, Button
from unittest.mock import patch, MagicMock

# Import app but we might need dummy app if BaselineApp is complex
from ui.app import BaselineApp
from ui.screens.settings import SettingsScreen

@pytest.mark.asyncio
async def test_settings_api_key_input(): 
    """Test that we can input an API key and save it."""
    app = BaselineApp(need_setup=False)
    
    async with app.run_test(size=(120, 40)) as pilot:
        # Navigate to Settings
        await pilot.click("#nav-settings")
        await pilot.pause(0.5)
        
        # Verify Screen
        assert app.query_one("SettingsScreen") is not None
        
        # Verify Input exists
        inp = app.query_one("#input-api-key", Input)
        assert inp is not None
        
        # Enter Key
        inp.value = "TEST_KEY_ISOLATED"
        
        # Mock Store
        with patch("lib.secrets_store.get_store") as mock_get_store:
            mock_store_instance = MagicMock()
            mock_store_instance.is_unlocked = True
            mock_get_store.return_value = mock_store_instance
            
            # Click Save using focus to ensure it scrolls into view
            btn = app.query_one("#btn-save-key")
            btn.focus()
            await pilot.press("enter")
            await pilot.pause(0.2)
            
            # Assert Saved
            mock_store_instance.set.assert_called_with("gemini_api_key", "TEST_KEY_ISOLATED")
            
            # Assert Input Cleared (UI feedback)
            assert inp.value == ""
