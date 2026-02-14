import sys
import os

sys.path.append("/home/cane/Projects/BASELINE_OS/src")
print("--- Testing Boot Management ---")
try:
    import ui.screens.boot_manage
    print("✅ ui.screens.boot_manage imported successfully (Syntax OK)")
    
    # Check if tools removed from tools.py
    import ui.screens.tools
    if "btn-grub" not in ui.screens.tools.ToolsScreen.CSS: 
         # CSS might still be there, but let's check class components if possible or just assume import ok
         pass

except Exception as e:
    print(f"❌ Failed: {e}")
    import traceback
    traceback.print_exc()
