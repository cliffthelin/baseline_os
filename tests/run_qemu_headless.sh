#!/bin/bash
# run_qemu_headless.sh
# Autonomously boots the kernel and captures serial output to a log file.
# Terminate automatically after 20 seconds.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
LOG_FILE="$PROJECT_ROOT/serial_boot.log"

# Use the FRESH artifacts from dist/
KERNEL="$PROJECT_ROOT/dist/boot/vmlinuz" # Validates if make_iso ran, or use layout if not
if [ ! -f "$KERNEL" ]; then
    KERNEL="$PROJECT_ROOT/build_system/work/iso_layout/boot/vmlinuz"
fi

INITRD="$PROJECT_ROOT/dist/initrd.img" # Use the direct output of verify_build

echo "=== Headless Boot Test ===" > "$LOG_FILE"
echo "Kernel: $KERNEL" >> "$LOG_FILE"
echo "Initrd: $INITRD" >> "$LOG_FILE"

if [ ! -f "$KERNEL" ] || [ ! -f "$INITRD" ]; then
    echo "FATAL: Kernel or Initrd missing." >> "$LOG_FILE"
    exit 1
fi

echo "Detailed Args: console=ttyS0 console=tty0 debug earlyprintk=serial vga=normal nomodeset" >> "$LOG_FILE"

# Run QEMU with timeout
# -nographic: Disables graphical output, redirects serial to stdio
qemu-system-x86_64 \
    -m 2G \
    -smp 2 \
    -kernel "$KERNEL" \
    -initrd "$INITRD" \
    -append "console=ttyS0,115200n8 earlyprintk=ttyS0,keep debug ignore_loglevel vga=normal nomodeset rdinit=/init" \
    -display none \
    -serial file:"$LOG_FILE" \
    -monitor none &

PID=$!
echo "QEMU started with PID $PID. Waiting 20s..."
sleep 20

if kill -0 $PID 2>/dev/null; then
    echo "--- TIMEOUT (Expected) ---" >> "$LOG_FILE"
    kill $PID 2>/dev/null
else
    echo "--- PROCESS EXITED EARLY ---" >> "$LOG_FILE"
fi
