import sys
import os
import time

# Unconditional log to prove execution
with open("/tmp/python_check.log", "w") as f:
    f.write("Python started inside fbterm!\n")

print("-" * 50)
print("DIAGNOSE COLORS START")
print("-" * 50)

# 1. Environment Variables
print(f"TERM: {os.environ.get('TERM')}")
print(f"TERMINFO: {os.environ.get('TERMINFO')}")
print(f"COLORTERM: {os.environ.get('COLORTERM')}")

# 2. Curses Detection
try:
    import curses
    curses.setupterm()
    colors = curses.tigetnum("colors")
    print(f"Curses detected colors: {colors}")
except Exception as e:
    print(f"Curses error: {e}")

# 3. Rich Detection
try:
    from rich.console import Console
    # Force auto detection with explicit terminal override
    # This ensures colors work even if stdin/stdout are redirected or not fully TTY-compliant
    c = Console(force_terminal=True)
    print(f"Rich detected color system (auto): {c.color_system}")
    
    # Try forcing 256
    c256 = Console(color_system="256")
    print(f"Rich forced 256 system: {c256.color_system}")
    
except Exception as e:
    print(f"Rich error: {e}")

print("-" * 50)
print("Running Visual Color Test (Standard ANSI 256 Colors)...")
# Standard ANSI 256 color sequence: ESC [ 48 ; 5 ; n m (set bg)
for i in range(16):
    for j in range(16):
        c = i * 16 + j
        # Set BG to color c, print spaces, reset
        sys.stdout.write(f"\x1b[48;5;{c}m {c:03} \x1b[0m")
    sys.stdout.write("\n")

print("-" * 50)
print("Diagnose complete. Sleeping for 10 seconds...")
time.sleep(10)
