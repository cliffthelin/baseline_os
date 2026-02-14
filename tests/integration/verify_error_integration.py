import os
import sys
import json
from pathlib import Path

# Mock environment
os.environ["BASELINE_MOCK"] = "1"

# Add src to path
sys.path.append(os.path.join(os.getcwd(), "src"))

from lib.runner import SafetyRunner, SafetyLevel
from lib.scan_tracker import ScanTracker
from lib.ai_context import get_system_context

def test_error_integration():
    print("=== Testing Unified Error Integration ===")
    
    # 1. Reset Tracker
    tracker = ScanTracker()
    tracker.update_scan_stats(failed=0)
    print("✓ Tracker reset to 0 failures.")
    
    # 2. Simulate Tool Failure via SafetyRunner
    runner = SafetyRunner()
    # We force a 'failure' by simulating returncode != 0
    # In Mock mode, we need to bypass the default 0 returncode or use a real failing command
    # Actually, let's un-mock just for this one command if possible, or just trust the code logic.
    # Let's mock a failure by temporarily overriding subprocess.run or checking the runner logic.
    
    # The runner code: if result["returncode"] != 0: ScanTracker().increment_scan("failed")
    # In BASELINE_MOCK, it returns returncode: 0. 
    # Let's disable mock for a second to run a non-existent command.
    os.environ.pop("BASELINE_MOCK", None)
    try:
        res = runner.run(["non_existent_command"], SafetyLevel.SAFE, tool_id="test.fail")
        print(f"✓ Runner executed non-existent command. Status: {res['status']}")
    finally:
        os.environ["BASELINE_MOCK"] = "1"
    
    # 3. Verify Tracker
    tracker = ScanTracker()
    if tracker.get_stats()["scans"]["failed"] > 0:
        print(f"✓ Header Status (ScanTracker) successfully updated: {tracker.get_stats()['scans']['failed']} Issues.")
    else:
        print("✗ Header Status (ScanTracker) NOT updated.")
        sys.exit(1)
        
    # 4. Verify AI Context
    ctx = get_system_context()
    if "test.fail" in ctx and "Exit -1" in ctx:
         print("✓ AI Context successfully included recent failure audit.")
    else:
         print("✗ AI Context missing audit trail.")
         # print(ctx)
         sys.exit(1)

    print("\n=== SUCCESS: Error Integration Verified ===")

if __name__ == "__main__":
    test_error_integration()
