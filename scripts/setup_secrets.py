#!/usr/bin/env python3
import os
import subprocess
import json
import sys
from pathlib import Path

# Default config
DEFAULT_PASS = "baseline"
API_KEY = "AIzaSyBNt-pSJCFN92O2tHXbKYvZJ4PAa3GX7Gk" # User provided key

def setup_secrets():
    print("🔐 Setting up Secure Secrets Store...")
    
    # Define paths
    # Match lib.persistence.get_data_dir logic usually ~/.baseline_os_vault/data
    home = Path.home()
    vault_root = home / ".baseline_os_vault" / "data"
    
    # If standard user (cane), use that path. 
    # If running as root, might be different, but let's stick to standard user path if possible 
    # or just use the relative path if widely used. 
    # Let's rely on standard location.
    
    if not vault_root.exists():
        print(f"Creating vault directory: {vault_root}")
        vault_root.mkdir(parents=True, exist_ok=True)
        
    secrets_file = vault_root / "secrets.enc"
    
    # Data to encrypt
    data = {
        "gemini_api_key": API_KEY
    }
    json_str = json.dumps(data)
    
    # OpenSSL Command
    # openssl enc -aes-256-cbc -pbkdf2 -salt -out secrets.enc -k password
    cmd = [
        "openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-salt",
        "-out", str(secrets_file),
        "-k", DEFAULT_PASS
    ]
    
    try:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, text=True, stderr=subprocess.PIPE)
        stdout, stderr = proc.communicate(input=json_str)
        
        if proc.returncode == 0:
            print(f"✅ Success! Secrets encrypted to: {secrets_file}")
            print(f"🔑 Password used: '{DEFAULT_PASS}'")
        else:
            print(f"❌ Encryption failed: {stderr}")
            sys.exit(1)
            
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    setup_secrets()
