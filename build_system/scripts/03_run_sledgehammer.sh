#!/bin/bash
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST_DIR="$SCRIPT_DIR/../../dist"

KERNEL="$DIST_DIR/boot/vmlinuz"
INITRD="$DIST_DIR/initrd.img"

# Use bochs-display which supports high resolution in legacy BIOS mode
qemu-system-x86_64 \
    -kernel "$KERNEL" \
    -initrd "$INITRD" \
    -append "console=tty0 rdinit=/init vga=0x31a fbcon=font:VGA8x16" \
    -m 2G \
    -enable-kvm \
    -cpu host \
    -device virtio-vga \
    -display gtk \
    -device usb-ehci \
    -device usb-mouse \
    -device usb-tablet \
    -drive file=/tmp/test_hdd.img,format=raw,if=virtio,index=0 \
    -drive file=/tmp/test_usb.img,format=raw,if=none,id=usb_stick \
    -device usb-storage,drive=usb_stick \
    -drive file=/tmp/test_cd.iso,format=raw,if=none,id=cdrom \
    -device scsi-cd,drive=cdrom

