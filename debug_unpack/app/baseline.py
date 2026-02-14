import sys
import os
import argparse

# Add current dir to path so imports work cleanly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ui.app import BaselineApp
from ui.theme_manager import ThemeManager
from lib.persistence import is_vault_configured
from lib.lvm import activate_lvm
from lib.raid import assemble_arrays
from lib.zfs import import_pools

def main():
    parser = argparse.ArgumentParser(description="Baseline OS TUI")
    parser.add_argument("--mock", action="store_true", help="Run in Mock Mode")
    parser.add_argument("--safe-graphics", action="store_true", help="Force Safe Graphics (ASCII/ANSI)")
    args = parser.parse_args()

    # Set mock mode via environment variable if flag is passed
    if args.mock:
        os.environ["BASELINE_MOCK"] = "1"
        print("Starting in MOCK MODE...")

    if args.safe_graphics:
        os.environ["BASELINE_SAFE_GRAPHICS"] = "1"
        print("Starting in SAFE GRAPHICS MODE...")
    
    # Bootstrap Theme System 
    # (Might fail if persistence root not set yet, handled inside)
    try:
        ThemeManager()
    except Exception as e:
        pass # Ignore, setup screen will run if needed

    # Activate storage layers to ensure volumes are available for reconnaissance
    activate_lvm()
    assemble_arrays()
    import_pools()
    
    # Bootstrap Display Settings from Vault (if available)
    try:
        from lib.display_manager import apply_kmscon_settings
        apply_kmscon_settings()
    except Exception as e:
        # Don't block boot on display settings
        pass

    # Check setup status
    need_setup = not is_vault_configured()

    app = BaselineApp(need_setup=need_setup)
    app.run()

if __name__ == "__main__":
    main()
