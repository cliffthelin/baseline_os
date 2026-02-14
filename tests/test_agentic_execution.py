import pytest
from textual.app import App
from textual.widgets import Input, Button, TabbedContent
from unittest.mock import MagicMock, patch
from ui.app import BaselineApp

@pytest.mark.asyncio
async def test_agentic_execution_flow():
    """Test that AI code blocks can be one-click executed."""
    app = BaselineApp(need_setup=False)
    
    # Use larger size to ensure buttons are visible/clickable
    async with app.run_test(size=(120, 40)) as pilot:
        
        # 1. Navigate to Terminal
        await pilot.click("#nav-term")
        await pilot.pause(0.5)
        
        term_screen = app.query_one("TerminalScreen")
        assert term_screen is not None
        
        # 2. Simulate User Input & AI Response with Code Block
        # We bypass the actual thread/network call and invoke the updater directly
        # to test the UI logic isolated from the API.
        
        test_code = "echo 'Agentic Mode Active'"
        ai_response = f"Here is the command you requested:\n```bash\n{test_code}\n```\n"
        
        # Inject response directly (simulating callback)
        term_screen._update_ai_log("Make it so", ai_response)
        await pilot.pause(0.2)
        
        # 3. Verify Button Visibility
        btn_run = term_screen.query_one("#btn-run-code", Button)
        assert "hidden" not in btn_run.classes
        
        # 4. Trigger "Run Code"
        # Use focus + enter for reliability
        btn_run.focus()
        await pilot.press("enter")
        await pilot.pause(0.5)
        
        # 5. Assert Input Population (Default Split View means both visible)
        # No tab switch needed in Split Mode
        term_input = term_screen.query_one("#term-input", Input)
        assert term_input.value == test_code
        
        # 6. Verify Focus
        assert term_screen.app.focused.id == "term-input"
        assert term_input.value == test_code
        
        # 7. (Optional) Verify input is focused - hard to test in pilot sometimes, but value is key.
