#!/bin/bash
set -e

# --- 🚀 Baseline OS: Rapid QEMU Tester ---
# This script builds the core system and pulls it straight into QEMU.
# No ISO required. Fast iteration.

PROJECT_ROOT=$(pwd)
DIST_DIR="$PROJECT_ROOT/dist"
TEST_HDD="/tmp/baseline_test_hdd.img"
TEST_USB="/tmp/baseline_test_usb.img"

echo "=== 🛡️ Stage 0: Host Requirement Validation ==="
for tool in qemu-system-x86_64 wget curl; do
    if ! command -v "$tool" &> /dev/null; then
        echo "❌ Tool missing: $tool"
        echo "   Please install it: sudo apt-get install -y qemu-system-x86-64"
        exit 1
    fi
done

# Ensure we have the kernel (from 01_fetch_robust_kernel.sh)
if [ ! -f "$DIST_DIR/boot/vmlinuz" ]; then
    echo "📥 Kernel missing. Fetching..."
    ./build_system/scripts/01_fetch_robust_kernel.sh
fi

echo "=== 🏗️ Stage 1: Fast Rebuild (Initramfs) ==="
# We only rebuild the initrd.img because that's where our Python code lives.
# We use separate filenames and work directories to avoid permission conflicts with sudo-built production artifacts.
export INITRD_FILENAME="test_initrd.img"
export INITRD_WORK_DIR="$PROJECT_ROOT/build_system/work/test_initramfs"
./build_system/scripts/02_build_kmscon_initrd.sh

echo "=== 💾 Stage 2: Preparing Virtual Disks ==="
if [ ! -f "$TEST_HDD" ]; then
    echo "  Creating 2GB Virtual HDD..."
    qemu-img create -f raw "$TEST_HDD" 2G
fi

if [ ! -f "$TEST_USB" ]; then
    echo "  Creating 1GB Virtual USB Stick..."
    qemu-img create -f raw "$TEST_USB" 1G
fi

echo "=== 🚀 Stage 3: Launching QEMU ==="
echo "--------------------------------------------------------"
echo "  Kernel: $DIST_DIR/boot/vmlinuz"
echo "  Initrd: $DIST_DIR/$INITRD_FILENAME"
echo "  HDD:    $TEST_HDD"
echo "  USB:    $TEST_USB"
echo "--------------------------------------------------------"

# Launch QEMU with the same flags as the 'Sledgehammer' run script
qemu-system-x86_64 \
    -kernel "$DIST_DIR/boot/vmlinuz" \
    -initrd "$DIST_DIR/$INITRD_FILENAME" \
    -append "console=tty0 rdinit=/init vga=0x31a fbcon=font:VGA8x16 baseline_mock=1" \
    -m 2G \
    -smp 2 \
    -enable-kvm \
    -cpu host \
    -device virtio-vga \
    -display gtk \
    -device usb-ehci \
    -device usb-mouse \
    -device usb-tablet \
    -drive file="$TEST_HDD",format=raw,if=virtio,index=0 \
    -drive file="$TEST_USB",format=raw,if=none,id=usb_stick \
    -device usb-storage,drive=usb_stick
