#!/bin/bash
set -e

# SLEDGEHAMMER STRATEGY: Use a known-good Pre-Compiled Kernel
# Source: Alpine Linux 3.19 (Virt optimized)

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST_DIR="$SCRIPT_DIR/../../dist"
mkdir -p "$DIST_DIR/boot"

echo "Using Host Kernel to ensure module compatibility..."

# Detect Host Kernel
HOST_KERNEL="/boot/vmlinuz-$(uname -r)"

if [ ! -f "$HOST_KERNEL" ]; then
    # Fallback to symlink if exists
    if [ -f "/boot/vmlinuz" ]; then
        HOST_KERNEL="/boot/vmlinuz"
    else
        echo "ERROR: Could not find host kernel: $HOST_KERNEL"
        exit 1
    fi
fi

echo "Copying $HOST_KERNEL to $DIST_DIR/boot/vmlinuz..."

cp "$HOST_KERNEL" "$DIST_DIR/boot/vmlinuz" 2>/dev/null || {
    echo "  (Standard copy failed, trying sudo...)"
    sudo cp "$HOST_KERNEL" "$DIST_DIR/boot/vmlinuz"
    # Ensure ownership is correct so user can package ISO later
    sudo chown $(id -u):$(id -g) "$DIST_DIR/boot/vmlinuz"
}

# Also ensure we have a fallback initrd (though we build our own usually)
echo "Kernel ready."
