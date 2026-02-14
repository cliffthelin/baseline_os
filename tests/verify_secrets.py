#!/usr/bin/env python3
import sys
import os
sys.path.append(os.path.join(os.getcwd(), "src"))

from lib.secrets_store import get_store
from lib.gemini_client import GeminiClient

def verify():
    print("🔐 Verifying Secrets Store Integration...")
    
    # 1. Store should be locked initially
    store = get_store()
    if store.is_unlocked:
        print("❌ Store unexpected unlocked!")
        sys.exit(1)
        
    client = GeminiClient()
    if client.api_key:
        print(f"❌ Client has key but store is locked? (Key: {client.api_key})")
        # Unless env var is set?
        if os.environ.get("GEMINI_API_KEY"):
             print("⚠️ Env var present, this test assumes clean env.")
        else:
             sys.exit(1)
             
    # 2. Unlock Store
    print("🔓 Unlocking store with password 'baseline'...")
    if store.unlock("baseline"):
        print("✅ Store unlocked.")
    else:
        print("❌ Failed to unlock store.")
        sys.exit(1)
        
    # 3. Check Key
    val = store.get("gemini_api_key")
    if val and val.startswith("AIza"):
        print(f"✅ Key found in store: {val[:8]}...")
    else:
        print(f"❌ Key missing or invalid: {val}")
        sys.exit(1)
        
    # 4. Check Client auto-load
    # Client initialized BEFORE unlock won't have it unless we re-init or it checks dynamically?
    # GeminiClient __init__ sets self.api_key ONCE. 
    # So we need new instance.
    client2 = GeminiClient()
    if client2.api_key == val:
        print("✅ GeminiClient loaded key from store.")
    else:
        print(f"❌ GeminiClient failed to load key. Got: {client2.api_key}")
        sys.exit(1)
        
    print("🎉 Verification Successful")

if __name__ == "__main__":
    verify()
