#!/bin/bash
# 07_integrate_recovery_tools.sh
# Harvests recovery tools and their dependencies into the initramfs.

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
INITRD_DIR="$PROJECT_ROOT/dist/initrd"

# Helper function (duplicated from 02_build_kmscon_initrd.sh for independence, or should be sourced)
copy_lib_recursive() {
    local bin="$1"
    # Find all dependencies using ldd
    local deps=$(ldd "$bin" 2>/dev/null | grep "=> /" | awk '{print $3}')
    
    for lib in $deps; do
        # Check if already copied
        if [ ! -f "$INITRD_DIR$lib" ]; then
            # Create dir structure
            local dir=$(dirname "$lib")
            mkdir -p "$INITRD_DIR$dir"
            # Copy file (dereference symlinks to ensure we get the content!)
            cp -L --remove-destination "$lib" "$INITRD_DIR$lib"
        fi
    done
}

harvest_tool() {
    local name="$1"
    local bin_path=$(which "$name" 2>/dev/null || true)
    
    # Check if we have it in downloads as a fallback (specifically for ddrescue)
    if [ -z "$bin_path" ] && [ "$name" = "ddrescue" ]; then
        if [ -f "$PROJECT_ROOT/build_system/downloads/ddrescue/ddrescue" ]; then
            bin_path="$PROJECT_ROOT/build_system/downloads/ddrescue/ddrescue"
            echo "  Found $name in downloads ($bin_path)."
        fi
    fi


    if [ -z "$bin_path" ]; then
        echo "  WARNING: Tool '$name' not found. Skipping."
        return 0
    fi
    
    echo "  Harvesting $name ($bin_path)..."
    # Ensure we use a clean path for the target if it came from downloads
    local target_bin="/usr/bin/$name"
    if [[ "$bin_path" == /usr/* ]] || [[ "$bin_path" == /bin/* ]] || [[ "$bin_path" == /sbin/* ]]; then
         target_bin="$bin_path"
    fi

    mkdir -p "$INITRD_DIR$(dirname "$target_bin")"
    cp -L --remove-destination "$bin_path" "$INITRD_DIR$target_bin"
    copy_lib_recursive "$bin_path"
}

echo "=== Stage 1: Harvesting Recovery Tools ==="

# TestDisk extracted in build_system/downloads/testdisk
TESTDISK_DIR="$PROJECT_ROOT/build_system/downloads/testdisk"
if [ -d "$TESTDISK_DIR" ]; then
    echo "  Harvesting TestDisk/PhotoRec from downloads..."
    mkdir -p "$INITRD_DIR/usr/bin"
    
    # Try static first, then dynamic
    if [ -f "$TESTDISK_DIR/testdisk_static" ]; then
        cp -L "$TESTDISK_DIR/testdisk_static" "$INITRD_DIR/usr/bin/testdisk"
    elif [ -f "$TESTDISK_DIR/testdisk" ]; then
        cp -L "$TESTDISK_DIR/testdisk" "$INITRD_DIR/usr/bin/testdisk"
        copy_lib_recursive "$TESTDISK_DIR/testdisk"
    fi

    if [ -f "$TESTDISK_DIR/photorec_static" ]; then
        cp -L "$TESTDISK_DIR/photorec_static" "$INITRD_DIR/usr/bin/photorec"
    elif [ -f "$TESTDISK_DIR/photorec" ]; then
        cp -L "$TESTDISK_DIR/photorec" "$INITRD_DIR/usr/bin/photorec"
        copy_lib_recursive "$TESTDISK_DIR/photorec"
    fi
fi

# Tools from environment
TOOLS_TO_HARVEST=(
    "ddrescue"
    "parted"
    "lsblk"
    "fdisk"
    "sfdisk"
    "wipefs"
    "blkid"
    "cryptsetup"
    "ntfs-3g"
    "mount"
    "umount"
    "mkfs.vfat"
    "fsck.ext4"
    "fsck.fat"
    "xfs_repair"
    "btrfs"
    "ntfsfix"
    "cfdisk"
    "grub-install"
    "efibootmgr"
    "smartctl"
    "stress-ng"
    "inxi"
    "memtester"
    "clamscan"
    "nwipe"
    "chntpw"
    "mdadm"
    "lvm"
    "zpool"
    "zfs"
    "wpa_supplicant"
    "wpa_passphrase"
    "killall"
    "ip"
    "ping"
)

for tool in "${TOOLS_TO_HARVEST[@]}"; do
    harvest_tool "$tool"
done

# Ensure busybox symlinks for networking if needed
# (Assuming Busybox is already in initrd/bin/busybox from 02_build_kmscon_initrd.sh)
if [ -f "$INITRD_DIR/bin/busybox" ]; then
    echo "  Checking Busybox networking applets..."
    ln -sf busybox "$INITRD_DIR/bin/udhcpc"
    ln -sf busybox "$INITRD_DIR/bin/ifconfig"
fi

echo "=== Stage 2: Creating Networking Helpers ==="
mkdir -p "$INITRD_DIR/usr/bin"
cat > "$INITRD_DIR/usr/bin/wifi_connect.sh" << 'EOF'
#!/bin/sh
if [ "$#" -lt 2 ]; then
    echo "Usage: wifi_connect.sh <SSID> <Passphrase> [interface]"
    exit 1
fi

SSID="$1"
PASS="$2"
IFACE="${3:-wlan0}"

echo "Configuring $IFACE for SSID: $SSID"

# Kill old instances
killall wpa_supplicant 2>/dev/null || true

# Generate config
mkdir -p /etc/wpa_supplicant
wpa_passphrase "$SSID" "$PASS" > /etc/wpa_supplicant/config.conf

# Start wpa_supplicant
wpa_supplicant -B -i "$IFACE" -c /etc/wpa_supplicant/config.conf

# Wait for association
echo "Waiting for association..."
sleep 5

# DHCP
udhcpc -i "$IFACE"
EOF
chmod +x "$INITRD_DIR/usr/bin/wifi_connect.sh"

echo "Tool Integration Complete."
