import pytest
from textual.app import App
from textual.widgets import Input
from ui.screens.terminal import TerminalScreen

@pytest.mark.asyncio
async def test_terminal_auto_focus():
    """Verify Terminal automatically focuses input on mount and tab switch."""
    
    app = App()
    screen = TerminalScreen()
    app.install_screen(screen, "term")
    
    async with app.run_test() as pilot:
        await app.push_screen("term")
        await pilot.pause(0.1)
        
        # 1. Verify Default Focus (Shell Input)
        focused = app.focused
        assert isinstance(focused, Input)
        assert focused.id == "term-input"
        
        # 2. Switch to Tabbed Layout -> Switch to AI Tab
        # We invoke switch_tab directly to bypass layout toggling complexity for this unit test
        # Actually, layout structure affects visibility, so we must toggle layout first to be valid?
        # Let's use action_toggle_layout twice to get to "Tabbed"
        screen.action_toggle_layout() # Side -> Stacked
        await pilot.pause(0.1)
        screen.action_toggle_layout() # Stacked -> Tabbed (Default AI)
        await pilot.pause(0.1)
        
        # Should default to AI tab focus
        focused = app.focused
        assert isinstance(focused, Input)
        assert focused.id == "ai-input"
        
        # 3. Switch to Shell Tab
        screen.switch_tab("shell")
        await pilot.pause(0.1)
        
        focused = app.focused
        assert isinstance(focused, Input)
        assert focused.id == "term-input"
