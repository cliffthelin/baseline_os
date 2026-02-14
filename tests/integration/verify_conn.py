import sys
import os
import shutil

# Set PYTHONPATH to src
sys.path.append("/home/cane/Projects/BASELINE_OS/src")

print("--- Testing Secrets Store ---")
try:
    from lib.secrets_store import get_store, SecretsStore
    
    # Mock file path for testing
    import lib.secrets_store
    lib.secrets_store.SECRETS_FILE = "/tmp/test_secrets.enc"
    
    store = get_store()
    print("Store initialized.")
    
    # Test Unlock (New)
    pwd = "testpassword"
    if store.unlock(pwd):
        print("✅ Store created/unlocked.")
    else:
        print("❌ Failed to unlock new store.")
        
    # Test Set/Get
    store.set("test_key", "secret_value")
    val = store.get("test_key")
    if val == "secret_value":
        print(f"✅ Set/Get verified: {val}")
    else:
        print(f"❌ Set/Get mismatch: {val}")
        
    # Test Persistence
    store.save()
    print("Saved to disk.")
    
    # Re-open
    store2 = SecretsStore()
    if store2.unlock(pwd):
        print("✅ Re-opened and unlocked.")
        if store2.get("test_key") == "secret_value":
             print("✅ Persistence verified.")
        else:
             print("❌ Persistence data missing.")
    else:
        print("❌ Failed to unlock existing store.")
        
    # Cleanup
    if os.path.exists("/tmp/test_secrets.enc"):
        os.remove("/tmp/test_secrets.enc")

except Exception as e:
    print(f"❌ Secrets Store Test Failed: {e}")
    # traceback
    import traceback
    traceback.print_exc()

print("\n--- Testing Connectivity Screen Import ---")
try:
    import ui.screens.connectivity
    print("✅ ui.screens.connectivity imported successfully (Syntax OK)")
except ImportError:
    print("⚠️  Textual not found, skipping UI import test.")
except Exception as e:
    print(f"❌ Import Failed: {e}")
    import traceback
    traceback.print_exc()
