#!/bin/bash
# QEMU Launch Script with Graphical Display & Mouse Support
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST_DIR="$SCRIPT_DIR/../../dist"

KERNEL="$DIST_DIR/boot/vmlinuz"
INITRD="$DIST_DIR/initrd.img"

# Launch QEMU with a graphical window
# Mouse support enabled via usb-tablet (absolute positioning)
qemu-system-x86_64 \
    -kernel "$KERNEL" \
    -initrd "$INITRD" \
    -append "console=tty1 rdinit=/init panic=5 vga=0x31a" \
    -m 2G \
    -cpu qemu64 \
    -device virtio-vga \
    -display gtk \
    -usb \
    -device usb-tablet
