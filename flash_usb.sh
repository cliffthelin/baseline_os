#!/bin/bash
set -e

# --- 🛰️ Baseline OS: Safe USB Flasher ---
# This script ensures you only flash to USB drives and warns you about existing data.

PROJECT_ROOT=$(pwd)
ISO_FILE="$PROJECT_ROOT/dist/baseline_os.iso"

echo "=== 🛡️ Stage 0: Environment Check ==="
if [[ $EUID -ne 0 ]]; then
   echo "❌ This script must be run with sudo to access block devices."
   exit 1
fi

if [ ! -f "$ISO_FILE" ]; then
    echo "❌ ISO not found at $ISO_FILE"
    echo "   Please run ./make_iso.sh first."
    exit 1
fi

echo "=== 🔎 Stage 1: Detecting USB Drives ==="
# Find only USB drives (Transport = usb), exclude loops and block devices that are not 'disk'
# Format: NAME,SIZE,MODEL,VENDOR,TRAN
echo "Available USB Drives:"
echo "--------------------------------------------------------------------------------"
printf "%-10s %-10s %-20s %-20s\n" "DEVICE" "SIZE" "MODEL" "VENDOR"
echo "--------------------------------------------------------------------------------"

# Filter for Disk type and USB transport
mapfile -t USB_DRIVES < <(lsblk -o NAME,SIZE,MODEL,VENDOR,TRAN,TYPE -d -n | grep "usb" | grep "disk")

if [ ${#USB_DRIVES[@]} -eq 0 ]; then
    echo "❌ No USB drives detected. Please insert a USB stick."
    exit 1
fi

for line in "${USB_DRIVES[@]}"; do
    dev=$(echo "$line" | awk '{print $1}')
    size=$(echo "$line" | awk '{print $2}')
    # Model and Vendor can have spaces, so we parse carefully
    model=$(lsblk -no MODEL "/dev/$dev")
    vendor=$(lsblk -no VENDOR "/dev/$dev")
    printf "%-10s %-10s %-20s %-20s\n" "/dev/$dev" "$size" "$model" "$vendor"
done
echo "--------------------------------------------------------------------------------"

# Check if target is provided as argument
if [ -n "$1" ]; then
    TARGET_NAME=$1
    echo "Target provided via argument: $TARGET_NAME"
else
    echo -n "👉 Select target device (e.g. sda): "
    read -r TARGET_NAME
fi

# Basic cleaning of input
TARGET_NAME=${TARGET_NAME#/dev/}

# VALIDATE: Is it a USB drive?
IS_USB=$(lsblk -no TRAN "/dev/$TARGET_NAME" | grep -i "usb" || true)
if [ -z "$IS_USB" ]; then
    echo "❌ ERROR: /dev/$TARGET_NAME is NOT a USB drive (or not found)."
    echo "   Safety abort! This script will only flash to USB transport devices."
    exit 1
fi

echo "=== 📁 Stage 2: Analyzing Target Data ==="
FILE_COUNT=0
PARTITIONS=$(lsblk -no NAME "/dev/$TARGET_NAME" | tail -n +2)

echo "Checking for existing files..."
for part in $PARTITIONS; do
    MOUNT_POINT=$(mktemp -d)
    if mount "/dev/$part" "$MOUNT_POINT" 2>/dev/null; then
        count=$(find "$MOUNT_POINT" -type f | wc -l)
        FILE_COUNT=$((FILE_COUNT + count))
        umount "$MOUNT_POINT"
    fi
    rm -rf "$MOUNT_POINT"
done

echo "=== 🚨 FINAL WARNING 🚨 ==="
MODEL=$(lsblk -no MODEL -d "/dev/$TARGET_NAME")
SIZE=$(lsblk -no SIZE -d "/dev/$TARGET_NAME")

echo "--------------------------------------------------------"
echo "TARGET DEVICE: /dev/$TARGET_NAME"
echo "MODEL:         $MODEL"
echo "SIZE:          $SIZE"
echo "FILES FOUND:   $FILE_COUNT files detected across partitions."
echo "--------------------------------------------------------"
echo "⚠️ EVERYTHING ON /dev/$TARGET_NAME WILL BE PERMANENTLY ERASED!"
echo ""
echo -n "Are you SURE you want to proceed? Type 'YES' (all caps) to confirm: "
read -r CONFIRM

if [ "$CONFIRM" != "YES" ]; then
    echo "Aborted by user."
    exit 0
fi

echo "=== 🚀 Stage 3: Flashing Baseline OS ==="
# Unmount any automounted partitions first
for part in $PARTITIONS; do
    umount "/dev/$part" 2>/dev/null || true
done

dd if="$ISO_FILE" of="/dev/$TARGET_NAME" bs=4M status=progress conv=fsync

echo ""
echo "✅ SUCCESS: Flash Complete!"
echo "You can now boot from /dev/$TARGET_NAME."
