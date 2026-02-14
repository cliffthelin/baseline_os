#!/bin/bash
# run_qemu_safe.sh
# Runs the ISO with standard VGA emulation (no virtio-gpu) to fix black screen issues.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
ISO_PATH="$PROJECT_ROOT/dist/baseline_os.iso"

if [ ! -f "$ISO_PATH" ]; then
    echo "ISO not found at $ISO_PATH"
    exit 1
fi

echo "🚀 Launching QEMU in Safe Mode (Standard VGA + Serial Log)..."
qemu-system-x86_64 \
    -enable-kvm \
    -m 2G \
    -cdrom "$ISO_PATH" \
    -boot d \
    -vga std \
    -serial stdio \
    -display gtk \
    -bios /usr/share/seabios/bios.bin \
    -name "BaselineOS Safe Mode"
