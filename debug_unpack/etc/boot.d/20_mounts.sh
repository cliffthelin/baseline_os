#!/bin/sh
# Module 20: Filesystem Mounts (Idempotent)
# Only mounts if not already mounted.

mount_if_needed() {
    local MOUNT_POINT="$1"
    local FS_TYPE="$2"
    local DEVICE="$3"

    if mountpoint -q "$MOUNT_POINT" 2>/dev/null || grep -q " $MOUNT_POINT " /proc/mounts 2>/dev/null; then
        echo "  [ OK ] $MOUNT_POINT already mounted."
    else
        echo "  [....] Mounting $MOUNT_POINT ($FS_TYPE)..."
        if mount -t "$FS_TYPE" "$DEVICE" "$MOUNT_POINT"; then
            echo "  [ OK ] Mounted $MOUNT_POINT"
        else
            echo "  [WARN] Failed to mount $MOUNT_POINT (Code $?)"
        fi
    fi
}

mount_if_needed /proc proc proc
mount_if_needed /sys sysfs sysfs
mount_if_needed /dev devtmpfs devtmpfs

# /dev/pts needs special handling
mkdir -p /dev/pts 2>/dev/null
mount_if_needed /dev/pts devpts devpts
