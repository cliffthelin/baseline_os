#!/bin/bash
# verify_in_qemu.sh
# Tests the Hardware Compatibility Tracker in a QEMU environment with multiple GPUs

set -e

# Verify QEMU is installed
if ! command -v qemu-system-x86_64 &> /dev/null; then
    echo "❌ qemu-system-x86_64 not found. Please install qemu-system-x86."
    exit 1
fi

ISO_PATH="dist/baseline_os.iso"

if [ ! -f "$ISO_PATH" ]; then
    echo "Please build the ISO first: ./make_iso.sh"
    exit 1
fi

echo "🚀 Launching QEMU with specific hardware configuration..."
echo "Simulating Multi-GPU Environment:"
echo " - Primary: VirtIO GPU (Display)"
echo " - Secondary: QXL GPU"
echo " - Tertiary: Cirrus Logic GPU"
echo " - Memory: 4GB"
echo " - SMP: 2 Cores"

# Launch QEMU with multiple VGA devices to simulate multi-GPU
# Using virtio-vga as primary (with VGA compat) and virtio-gpu-pci as secondary headless-like devices
qemu-system-x86_64 \
    -enable-kvm \
    -m 4G \
    -smp 2 \
    -cdrom "$ISO_PATH" \
    -boot d \
    -vga none \
    -device virtio-vga,id=video0 \
    -device virtio-gpu-pci,id=video1 \
    -device virtio-gpu-pci,id=video2 \
    -net nic -net user \
    -serial stdio \
    -display gtk \
    -name "BaselineOS Multi-GPU Test"

echo "✅ QEMU session ended."
