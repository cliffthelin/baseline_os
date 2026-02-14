#!/bin/sh
# Module 10: Directory Creation (Idempotent)

# Note: We pre-created these directories in the initramfs build.
# This script ensures they exist, just in case.

DIRS="/proc /sys /dev /tmp /run /run/udev /run/user/0 /var /dev/pts"

echo "Checking directories..."

for D in $DIRS; do
    if [ -d "$D" ]; then
        echo "  [ OK ] $D already exists."
    else
        echo "  [....] Creating $D..."
        if mkdir -p "$D"; then
            echo "  [ OK ] Created $D"
        else
            echo "  [WARN] Failed to create $D (Code $?)"
            # Don't fail the module, let 'mount' try later.
        fi
    fi
done

# done
