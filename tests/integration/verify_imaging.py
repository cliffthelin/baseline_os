import sys
import os

sys.path.append("/home/cane/Projects/BASELINE_OS/src")
print("--- Testing Imaging Screen ---")
try:
    import ui.screens.imaging
    print("✅ ui.screens.imaging imported successfully (Syntax OK)")
    
    # Check that tools.py is gone
    if os.path.exists("/home/cane/Projects/BASELINE_OS/src/ui/screens/tools.py"):
         print("❌ Error: tools.py still exists!")
    else:
         print("✅ tools.py successfully removed.")

except Exception as e:
    print(f"❌ Failed: {e}")
    import traceback
    traceback.print_exc()

print("\n--- Testing Diagnostics Import Again (Regression Check) ---")
try:
    import ui.screens.diagnostics
    print("✅ ui.screens.diagnostics still constructs OK")
except Exception as e:
    print(f"❌ Regression in Diagnostics: {e}")
