#!/bin/bash
# run_qemu_debug.sh
# Boots the kernel directly (bypassing ISO bootloader) to capture kernel logs via serial console.
# Useful for debugging "Black Screen" hangs.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Use the artifacts from the build workspace
KERNEL="$PROJECT_ROOT/build_system/work/iso_layout/boot/vmlinuz"
INITRD="$PROJECT_ROOT/dist/initrd.img"

# Fallback to iso_layout if dist doesn't have it
if [ ! -f "$INITRD" ]; then
    INITRD="$PROJECT_ROOT/build_system/work/iso_layout/boot/initrd.img"
fi

if [ ! -f "$KERNEL" ] || [ ! -f "$INITRD" ]; then
    echo "❌ Kernel/Initrd not found."
    echo "   Checked: $KERNEL"
    echo "   Checked: $INITRD"
    echo "   Please build first: sudo ./make_iso.sh"
    exit 1
fi

echo "🚀 Launching QEMU in DEBUG Mode (Direct Kernel Boot + Serial Console)..."
echo "--- Using Kernel: $KERNEL"
echo "--- Using Initrd: $INITRD"
echo "--- Console: ttyS0 (serial → your terminal)"
echo "Press Ctrl+A then X to exit QEMU."
echo ""

# IMPORTANT: console=ttyS0 MUST be LAST so /dev/console maps to serial.
# This ensures init's "exec >/dev/console" sends output to our terminal.
qemu-system-x86_64 \
    -enable-kvm \
    -m 4G \
    -smp 2 \
    -kernel "$KERNEL" \
    -initrd "$INITRD" \
    -append "console=tty0 console=ttyS0,115200 earlyprintk=ttyS0,keep debug ignore_loglevel vga=normal rdinit=/init" \
    -nographic \
    -serial mon:stdio \
    -no-reboot
