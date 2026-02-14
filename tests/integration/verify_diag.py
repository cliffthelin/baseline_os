import sys
import os
import time

sys.path.append("/home/cane/Projects/BASELINE_OS/src")

print("--- Testing Boot Tracker ---")
try:
    from lib.boot_tracker import BootTracker
    
    # Mock file path for testing
    import lib.boot_tracker
    lib.boot_tracker.BOOT_HISTORY_FILE = "/tmp/test_boot_history.json"
    if os.path.exists("/tmp/test_boot_history.json"):
        os.remove("/tmp/test_boot_history.json")
    
    tracker = BootTracker()
    print("Initialized Tracker.")
    
    tracker.log_attempt("TestOS", "MethodA", "param=1")
    tracker.log_attempt("TestOS", "MethodB", "param=2")
    
    hist = tracker.get_history()
    if len(hist) == 2:
        print(f"✅ Logged 2 entries. Last: {hist[0]['method']}")
    else:
        print(f"❌ Logging failed. Count: {len(hist)}")
        
    tracker.mark_success(0) # Mark last (which is 0 in reverse sort? No wait)
    # logic in test: get_history returns sorted reverse.
    # mark_success index refers to self.history list index. 
    # self.history is append list. So index -1 is last added.
    # In tracker.py: mark_success(index=-1).
    if tracker.mark_success():
         print("✅ Marked success.")
    else:
         print("❌ Mark success failed.")
         
    # Check persistence
    tracker2 = BootTracker()
    hist2 = tracker2.get_history()
    if hist2[0]['status'] == 'Success':
         print("✅ Persistence verified.")
    else:
         print(f"❌ Persistence failed. Status: {hist2[0].get('status')}")

except Exception as e:
    print(f"❌ Boot Tracker Failed: {e}")
    import traceback
    traceback.print_exc()

print("\n--- Testing Diagnostics Screen Import ---")
try:
    import ui.screens.diagnostics
    print("✅ ui.screens.diagnostics imported successfully (Syntax OK)")
except ImportError:
    print("⚠️  Textual not found, skipping UI import test.")
except Exception as e:
    print(f"❌ Import Failed: {e}")
