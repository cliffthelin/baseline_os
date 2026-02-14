import sys
import os

sys.path.append("/home/cane/Projects/BASELINE_OS/src")
print("--- Testing Disk Management ---")
try:
    import ui.screens.disks
    print("✅ ui.screens.disks imported successfully (Syntax OK)")
    
    from lib.hardware import get_hardware_info
    info = get_hardware_info()
    if info.get('drives'):
        print(f"✅ Hardware Lib returned {len(info['drives'])} drives.")
    else:
        print("⚠️  Hardware Lib returned no drives (VM?)")

except Exception as e:
    print(f"❌ Failed: {e}")
    import traceback
    traceback.print_exc()
