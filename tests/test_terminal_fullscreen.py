import pytest
from textual.app import App
from textual.widgets import Input, Button
from unittest.mock import MagicMock, patch
from ui.screens.terminal import TerminalScreen

@pytest.mark.asyncio
async def test_terminal_fullscreen_and_clipboard():
    """Test TerminalScreen as a Full Screen overlay with Clipboard actions."""
    
    # 1. Setup Mock Clipboard
    with patch("lib.clipboard.get_system_text") as mock_get_text, \
         patch("lib.clipboard.set_text") as mock_set_text:
        
        mock_get_text.return_value = "clipboard_content_123"
        
        # 2. Init App & Screen
        app = App()
        screen = TerminalScreen()
        app.install_screen(screen, "term")
        
        async with app.run_test(size=(120, 40)) as pilot:
            await app.push_screen("term")
            await pilot.pause(0.1)
            
            # 3. Test PASTE Action
            # Focus the input explicitly
            inp = screen.query_one("#term-input", Input)
            screen.set_focus(inp)
            await pilot.pause(0.1)
            
            # Trigger paste via action method directly (easier than button finding in test sometimes)
            screen.action_paste_input()
            
            # Assert Input value
            inp = screen.query_one("#term-input", Input)
            assert "clipboard_content_123" in inp.value
            
            # 4. Test COPY Action
            # Set up "Last Code Block" simulation
            screen.pending_code = "echo 'Hello World'"
            
            # Trigger action
            screen.action_copy_output()
            
            # Verify set_text called
            mock_set_text.assert_called_with("echo 'Hello World'")
            
            # 5. Verify Back Action (Pop)
            # We can't easily test 'pop_screen' effect on the stack in valid pilot state in one go, 
            # but we can verify the method exists and calls app.pop_screen
            with patch.object(app, "pop_screen") as mock_pop:
                screen.action_back()
                mock_pop.assert_called_once()
