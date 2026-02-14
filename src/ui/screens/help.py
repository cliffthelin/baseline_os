from textual.app import ComposeResult
from textual.widgets import Label, Markdown, Footer, Button, Tree, ContentSwitcher, Static
from textual.containers import Vertical, Horizontal, VerticalScroll
from ui.screens.ai_chat import AIChatWidget
from ui.help_content import HELP_TOPICS
from lib.persistence import get_vault_root, get_public_vault_root, is_vault_encrypted, _IS_VAULT_UNLOCKED

class HelpScreen(Static):
    """Refactored Help Screen with Tree Navigation"""
    
    # Static/Widget does not use BINDINGS in the same way, usually passed to app or focused.
    # We remove bindings or rely on App bindings.

    CSS = """
    HelpScreen {
        layers: base;
        background: $background;
    }
    
    /* Layout */
    #help-container {
        height: 1fr;
        width: 1fr;
    }
    
    /* Sidebar (Tree) */
    #help-sidebar {
        width: 30;
        height: 1fr;
        dock: left;
        border-right: solid $primary;
        background: $surface;
    }
    
    Tree {
        padding: 1;
        background: $surface;
    }
    
    /* Content Area */
    #help-content {
        height: 1fr;
        width: 1fr;
        padding: 2;
        background: $background;
    }
    
    /* Markdown Styling */
    Markdown {
        background: $background;
        color: $foreground;
    }
    
    /* Storage Settings Styling */
    .section-title {
        text-style: bold;
        color: $accent;
        margin-bottom: 1;
    }
    .path-display {
        background: $surface;
        padding: 1;
        border: solid $secondary;
        margin-bottom: 2;
    }
    #vault-tree, #public-tree {
        height: 15;
        border: solid $primary-background;
        margin-bottom: 1;
    }
    .help-text-small {
        font-size: 80%;
        color: $text-muted;
        margin-bottom: 2;
    }
    .mt-2 {
        margin-top: 2;
    }
    """

    def compose(self) -> ComposeResult:
        with Horizontal(id="help-container"):
            # Sidebar
            with Vertical(id="help-sidebar"):
                tree: Tree[dict] = Tree("Baseline OS Help")
                tree.root.expand()
                
                # Documentation & Help Section
                docs = tree.root.add("Documentation & Help", expand=True)
                docs.add_leaf("Setup & Installation", data={"id": "setup"})
                docs.add_leaf("Features Overview", data={"id": "features"})
                docs.add_leaf("Walkthrough", data={"id": "walkthrough"})
                docs.add_leaf("Package Info", data={"id": "packages"})
                docs.add_leaf("AI Setup", data={"id": "ai_setup"})
                
                # Tools
                tree.root.add_leaf("AI Chat", data={"id": "ai_chat"})
                tree.root.add_leaf("Vault Settings", data={"id": "storage"})
                
                yield tree
            
            # Main Content Switcher
            with ContentSwitcher(initial="doc-view", id="help-content"):
                
                # 1. Document Viewer (Markdown)
                with VerticalScroll(id="doc-view"):
                    yield Markdown("# Welcome to Baseline OS Help\nSelect a topic from the sidebar.", id="md-viewer")
                
                # 2. AI Chat
                with Vertical(id="ai_chat"):
                    yield AIChatWidget()
                    
                # 3. Vault & Storage Settings
                with VerticalScroll(id="storage"):
                     from textual.widgets import DirectoryTree
                     
                     # --- PERSONAL VAULT (PRIVATE) ---
                     yield Label("Personal Persistence Vault (Private)", classes="section-title")
                     
                     status = "🔓 Unlocked" if _IS_VAULT_UNLOCKED else "🔒 Locked"
                     if not is_vault_encrypted(): status = "🔓 Unencrypted"
                     
                     yield Label(f"Status: {status} | Location: {get_vault_root()}", classes="help-text")
                     
                     with Horizontal(classes="sub-action-bar"):
                         yield Button("Refresh", id="btn-vault-refresh")
                         yield Button("Change Location", variant="warning", id="btn-change-persist")
                     
                     yield DirectoryTree(str(get_vault_root()), id="vault-tree")
                     yield Label("Stores your custom settings, API keys, and private logs.", classes="help-text-small")

                     # --- PUBLIC VAULT (DOCUMENTATION) ---
                     yield Label("Documentation Vault (Public)", classes="section-title mt-2")
                     
                     yield Label(f"Location: {get_public_vault_root()}", classes="help-text")
                     
                     with Horizontal(classes="sub-action-bar"):
                         yield Button("Refresh", id="btn-public-refresh")
                         yield Button("Relocate Docs", variant="primary", id="btn-change-public")
                     
                     yield DirectoryTree(str(get_public_vault_root()), id="public-tree")
                     yield Label("Global manuals, walkthroughts, and community guides.", classes="help-text-small")

        # Removed redundant Footer() call here to fix double footer

    def on_tree_node_selected(self, event: Tree.NodeSelected) -> None:
        """Handle tree navigation."""
        node_data = event.node.data
        if not node_data:
            return
            
        view_id = node_data.get("id")
        switcher = self.query_one(ContentSwitcher)
        
        if view_id in HELP_TOPICS:
            # Load Markdown Content
            md_widget = self.query_one("#md-viewer", Markdown)
            md_widget.update(HELP_TOPICS[view_id])
            switcher.current = "doc-view"
            
        elif view_id == "ai_chat":
            switcher.current = "ai_chat"
            
        elif view_id == "storage":
            switcher.current = "storage"

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-change-persist":
            from ui.screens.persistence_setup import PersistenceSetupScreen
            self.app.push_screen(PersistenceSetupScreen())
        elif event.button.id == "btn-vault-refresh":
            try:
                self.query_one("#vault-tree", DirectoryTree).reload()
                self.notify("Personal Vault Refreshed")
            except:
                pass
        elif event.button.id == "btn-public-refresh":
            try:
                self.query_one("#public-tree", DirectoryTree).reload()
                self.notify("Public Docs Refreshed")
            except:
                pass
        elif event.button.id == "btn-change-public":
            # Just a placeholder/notify for now or reuse setup screen with a flag? 
            # Reusing the setup screen with a mode flag is best.
            from ui.screens.persistence_setup import PersistenceSetupScreen
            self.app.push_screen(PersistenceSetupScreen(mode="public"))

    def action_back(self):
        self.app.switch_dashboard()
