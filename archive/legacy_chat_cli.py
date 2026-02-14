#!/usr/bin/env python3
import os
import sys
import readline
import textwrap

# Ensure src is in path
sys.path.append("/app/src")

try:
    from lib.gemini_client import GeminiClient
    from lib.ai_context import get_system_context
except ImportError:
    # Fallback if running from a different cwd for some reason
    sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
    from lib.gemini_client import GeminiClient
    from lib.ai_context import get_system_context

# ANSI Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"

def print_markdown(text):
    """Simple markdown-like printer (just indenting and wrapping for now)."""
    # Rich is likely not available in this raw shell context or we want to keep it simple/native
    print(f"{GREEN}{text}{RESET}")

def main():
    print(f"{BOLD}🧠 Baseline OS - Gemini CLI{RESET}")
    print(f"{DIM}Type 'exit' to quit. Type '/context' to attach system logs.{RESET}")
    print("-" * 50)

    client = GeminiClient()

    # Check Key
    if not client.api_key:
        print(f"{YELLOW}Warning: Gemini API Key not found in environment.{RESET}")
        
        # Try unlocking vault
        from lib.persistence import unlock_vault, is_vault_encrypted
        if is_vault_encrypted():
            print(f"{CYAN}Vault is encrypted. Please enter password to unlock secrets.{RESET}")
            import getpass
            pwd = getpass.getpass("Vault Password: ")
            if unlock_vault(pwd):
                print(f"{GREEN}Vault unlocked.{RESET}")
                # Re-init client to grab key from store
                client = GeminiClient()
            else:
                print(f"{RED}Failed to unlock vault.{RESET}")

    if not client.api_key:
        try:
            key = input(f"{BOLD}Enter API Key (or press Enter to skip):{RESET} ").strip()
            if key:
                client.set_api_key(key)
                print(f"{GREEN}Key saved for this session.{RESET}")
            else:
                print(f"{RED}No key provided. Exiting.{RESET}")
                return
        except KeyboardInterrupt:
            return

    history = []
    
    while True:
        try:
            prompt = input(f"\n{CYAN}User > {RESET}")
            if not prompt.strip():
                continue
            
            if prompt.lower() in ["exit", "quit"]:
                break
            
            if prompt.lower() == "/context":
                print(f"{YELLOW}Gathering system context...{RESET}")
                ctx = get_system_context()
                print(f"{DIM}Context attached ({len(ctx)} bytes).{RESET}")
                client.append_history(f"Here is the system context:\n{ctx}", "Acknowledged system context.")
                continue

            print(f"{DIM}Thinking...{RESET}", end="", flush=True)
            
            # Simple synchronous call
            try:
                response = client.generate_content(prompt)
                # Clear "Thinking..." line
                print("\r" + " " * 20 + "\r", end="")
                
                print(f"{GREEN}Gemini >{RESET}")
                print(response)
                
            except Exception as e:
                print(f"\n{RED}Error: {e}{RESET}")

        except KeyboardInterrupt:
            print("\n(Interrupted. Type 'exit' to quit)")
        except EOFError:
            break

if __name__ == "__main__":
    main()
