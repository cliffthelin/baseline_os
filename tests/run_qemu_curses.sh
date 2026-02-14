#!/bin/bash
# run_qemu_curses.sh
# Runs QEMU in Curses mode (Text-only inside terminal).
# Useful if ALL graphical windows (GTK, SDL) fail or hang.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
ISO_PATH="$PROJECT_ROOT/dist/baseline_os.iso"

if [ ! -f "$ISO_PATH" ]; then
    echo "ISO not found at $ISO_PATH"
    exit 1
fi

echo "🚀 Launching QEMU in Curses/Text Mode..."
echo "NOTE: Graphics are disabled. You will only see text output."
echo "Press 'Esc+2' to switch to QEMU monitor if needed."
echo "Press 'Alt+F1...F6' to switch virtual terminals (if captured)."

qemu-system-x86_64 \
    -enable-kvm \
    -m 2G \
    -cdrom "$ISO_PATH" \
    -boot d \
    -display curses \
    -vga std \
    -bios /usr/share/seabios/bios.bin \
    -name "BaselineOS (Text Mode)"
