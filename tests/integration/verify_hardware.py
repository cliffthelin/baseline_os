import sys
import os
import json

sys.path.append("/home/cane/Projects/BASELINE_OS/src")

from lib.hardware import get_hardware_info

print("Testing Hardware Info Parser (JSON)...")
try:
    info = get_hardware_info()
    print(json.dumps(info, indent=2))
    
    # Assertions
    if info["system"]["distro"] == "Baseline OS" and info["system"]["host"] == "Unknown":
        print("⚠️  Warning: System info checks failed or defaults used.")
    else:
        print("✅ System Info found.")
        
    if info["cpu"]["model"] != "Unknown":
        print(f"✅ CPU Found: {info['cpu']['model']}")
    else:
        print("❌ CPU Missing")

    if info["drives"]:
        print(f"✅ Drives Found: {len(info['drives'])}")
    else:
        print("⚠️  No drives found (VM?)")

except Exception as e:
    print(f"❌ Failed: {e}")
    import traceback
    traceback.print_exc()
