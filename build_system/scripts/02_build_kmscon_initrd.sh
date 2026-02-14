#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST_DIR="$SCRIPT_DIR/../../dist"
INITRD_DIR="$SCRIPT_DIR/../../build_system/work/initramfs"

echo "=== Building Initramfs with KMSCON ==="

# Clean work dir
rm -rf "$INITRD_DIR"
# CRITICAL: Delete old artifact to prevent stale builds if this script fails
rm -f "$DIST_DIR/initrd.img"

mkdir -p "$INITRD_DIR/bin" "$INITRD_DIR/sbin" "$INITRD_DIR/lib" "$DIST_DIR"
mkdir -p "$INITRD_DIR/usr/lib" "$INITRD_DIR/usr/share"
# Pre-create mount points so we don't rely on mkdir at boot
mkdir -p "$INITRD_DIR/proc" "$INITRD_DIR/sys" "$INITRD_DIR/dev" "$INITRD_DIR/tmp"
mkdir -p "$INITRD_DIR/run" "$INITRD_DIR/var" "$INITRD_DIR/mnt"

# 1. Busybox
echo "Copying Busybox..."
cp "$DIST_DIR/busybox/busybox" "$INITRD_DIR/bin/busybox"
chmod +x "$INITRD_DIR/bin/busybox"

# Create essential symlinks immediately
ln -s busybox "$INITRD_DIR/bin/sh"
ln -s busybox "$INITRD_DIR/bin/ash"
ln -s busybox "$INITRD_DIR/bin/echo"
ln -s busybox "$INITRD_DIR/bin/mount"
ln -s busybox "$INITRD_DIR/bin/mkdir"
ln -s busybox "$INITRD_DIR/bin/cat"
ln -s busybox "$INITRD_DIR/bin/sleep"
ln -s busybox "$INITRD_DIR/bin/dmesg"
ln -s busybox "$INITRD_DIR/bin/cttyhack"
ln -s busybox "$INITRD_DIR/bin/setsid"

# 2. Python
echo "Copying Python..."
mkdir -p "$INITRD_DIR/opt"
cp -r "$DIST_DIR/python" "$INITRD_DIR/opt/python"

# 3. Application Code
echo "Copying App..."
mkdir -p "$INITRD_DIR/app"
cp -r "$SCRIPT_DIR/../../src"/* "$INITRD_DIR/app/"

# 3b. Copy Documentation (for Credits/Library)
echo "Copying Documentation..."
mkdir -p "$INITRD_DIR/app/docs"
cp -r "$SCRIPT_DIR/../../docs"/* "$INITRD_DIR/app/docs/"

# 4. KMSCON & Dependencies (Favor Prebuilt 9.3 if available)
echo "Harvesting KMSCON..."
PREBUILT_KMSCON_DIR="$(pwd)/build_system/prebuilt/kmscon_v9.3"
if [ -d "$PREBUILT_KMSCON_DIR" ]; then
    echo "Using prebuilt KMSCON 9.3.0..."
    KMSCON_BIN="$PREBUILT_KMSCON_DIR/libexec/kmscon"
    KMSCON_WRAPPER="$PREBUILT_KMSCON_DIR/bin/kmscon"
    KMSCON_MOD_DIR="$PREBUILT_KMSCON_DIR/lib/kmscon"
    KMSCON_LIB_DIR="$PREBUILT_KMSCON_DIR/lib"
    
    cp "$KMSCON_BIN" "$INITRD_DIR/bin/kmscon"
    # Note: We don't use the wrapper script in initrd as we call the bin directly
else
    echo "Using system KMSCON..."
    KMSCON_BIN="/usr/libexec/kmscon/kmscon"
    KMSCON_MOD_DIR="/usr/lib/x86_64-linux-gnu/kmscon"
    KMSCON_LIB_DIR=""
    
    if [ ! -f "$KMSCON_BIN" ]; then
        echo "ERROR: kmscon binary not found at $KMSCON_BIN. Did you install it?"
        exit 1
    fi
    cp "$KMSCON_BIN" "$INITRD_DIR/bin/kmscon"
fi
chmod +x "$INITRD_DIR/bin/kmscon"

echo "Copying Shared Libraries..."

# Helper function to copy libs with directory structure
copy_lib_recursive() {
    local bin="$1"
    local extra_path="$2" # Optional: LD_LIBRARY_PATH
    # Find all dependencies using ldd
    local deps
    if [ -n "$extra_path" ]; then
        deps=$(LD_LIBRARY_PATH="$extra_path" ldd "$bin" 2>/dev/null | grep "=> /" | awk '{print $3}')
    else
        deps=$(ldd "$bin" 2>/dev/null | grep "=> /" | awk '{print $3}')
    fi
    
    for lib in $deps; do
        # Target path in initrd
        local target_lib="$lib"
        
        # If the lib is in our prebuilt dir, put it in /lib instead of the deep path
        if [[ "$lib" == *"/build_system/prebuilt/"* ]]; then
            target_lib="/lib/$(basename "$lib")"
        fi
        
        if [ ! -f "$INITRD_DIR$target_lib" ]; then
            # Create dir structure
            local dir=$(dirname "$target_lib")
            mkdir -p "$INITRD_DIR$dir"
            # Copy file (dereference symlinks to ensure we get the content!)
            cp -L --remove-destination "$lib" "$INITRD_DIR$target_lib"
        fi
    done
}

# 1. Harvest Main Binary Deps
echo "  Resloving KMSCON deps..."
copy_lib_recursive "$KMSCON_BIN" "$KMSCON_LIB_DIR"

# 2. Harvest Plugin deps (Pango, Pixman, etc)
# We must find the modules first.
if [ -d "$KMSCON_MOD_DIR" ]; then
    echo "  Resolving KMSCON Module deps..."
    TARGET_MOD_DIR="/usr/lib/x86_64-linux-gnu/kmscon"
    mkdir -p "$INITRD_DIR$TARGET_MOD_DIR"
    cp -r "$KMSCON_MOD_DIR"/* "$INITRD_DIR$TARGET_MOD_DIR/"
    
    for mod in "$INITRD_DIR$TARGET_MOD_DIR"/*.so; do
        [ -f "$mod" ] || continue
        # Use full path for ldd
        copy_lib_recursive "$mod" "$KMSCON_LIB_DIR"
    done
fi

# Add explicit libs that might be missed
EXTRA_LIBS="/usr/lib/x86_64-linux-gnu/libpangoft2-1.0.so.0 /usr/lib/x86_64-linux-gnu/libpixman-1.so.0"
for lib in $EXTRA_LIBS; do
    if [ -f "$lib" ]; then
        if [ ! -f "$INITRD_DIR$lib" ]; then
             dir=$(dirname "$lib")
             mkdir -p "$INITRD_DIR$dir"
             cp -L --remove-destination "$lib" "$INITRD_DIR$lib"
             # Also get deps of these explicitly
             copy_lib_recursive "$lib"
        fi
    fi
done

# 5a. Harvest Udev & Udevadm (Required for KMSCON seat assignment)
echo "Harvesting Udevd & Udevadm..."
UDEVD_BIN="/usr/lib/systemd/systemd-udevd"
UDEVADM_BIN="/usr/bin/udevadm"
mkdir -p "$INITRD_DIR/usr/lib/systemd"
cp "$UDEVD_BIN" "$INITRD_DIR/usr/lib/systemd/"
cp "$UDEVADM_BIN" "$INITRD_DIR/bin/udevadm"
chmod +x "$INITRD_DIR/bin/udevadm"

# Udev Shared Libs (Trigger on both binaries)
echo "Copying Udev Libs..."
# Combined ldd
UDEV_LIBS=$(ldd "$UDEVD_BIN" "$UDEVADM_BIN" | grep "=> /" | awk '{print $3}' | sort -u)
for lib in $UDEV_LIBS; do
    cp -n -L "$lib" "$INITRD_DIR/lib/"
done

# Harvest Udev Helpers (Critical for Input Detection - input_id, v4l_id, etc)
echo "Harvesting Udev Helpers..."
mkdir -p "$INITRD_DIR/lib/udev"
for helper in /lib/udev/*; do
    # Only copy executable files
    if [ -f "$helper" ] && [ -x "$helper" ]; then
        cp "$helper" "$INITRD_DIR/lib/udev/"
        # Copy dependencies for helpers (e.g. libblkid for ata_id, libinput for device-group)
        copy_lib_recursive "$helper"
    fi
done

# Copy Udev Rules
echo "Copying Udev Rules..."
mkdir -p "$INITRD_DIR/lib/udev/rules.d" "$INITRD_DIR/etc/udev/rules.d"
cp /lib/udev/rules.d/*.rules "$INITRD_DIR/lib/udev/rules.d/" 2>/dev/null || true
cp /etc/udev/rules.d/*.rules "$INITRD_DIR/lib/udev/rules.d/" 2>/dev/null || true

# CRITICAL: Manually tag input devices for KMSCON seat0
# KMSCON won't open input devices unless they are tagged with 'seat' and belong to the correct seat.
cat > "$INITRD_DIR/lib/udev/rules.d/99-kmscon-input.rules" << 'UDEV_EOF'
SUBSYSTEM=="input", TAG+="seat", ENV{ID_SEAT}="seat0"
UDEV_EOF
# Ensure we have a seat rule even if host doesn't (Force seat0 for all)
# Force all input/graphics to seat0 and ensure they are recognized as inputs
cat > "$INITRD_DIR/lib/udev/rules.d/99-force-seat.rules" << 'UDEV_EOF'
# Force all input devices to be recognized and assigned to seat0
SUBSYSTEM=="input", ACTION=="add", TAG+="seat", ENV{ID_SEAT}="seat0", ENV{ID_INPUT}="1"
# Force USB Tablet/Mouse to be treated as such (if udev matching fails)
SUBSYSTEM=="input", ATTRS{name}=="*Tablet*", ENV{ID_INPUT_TABLET}="1", ENV{ID_INPUT_MOUSE}="1"
SUBSYSTEM=="input", ATTRS{name}=="*Mouse*", ENV{ID_INPUT_MOUSE}="1"
# Graphics
SUBSYSTEM=="graphics", TAG+="seat", ENV{ID_SEAT}="seat0"
UDEV_EOF

# Copy loader - FORCE placement at /lib64/ld-linux-x86-64.so.2
mkdir -p "$INITRD_DIR/lib64"
LOADER_SRC=""
if [ -f /lib64/ld-linux-x86-64.so.2 ]; then
    LOADER_SRC="/lib64/ld-linux-x86-64.so.2"
elif [ -f /lib/x86_64-linux-gnu/ld-linux-x86-64.so.2 ]; then
    LOADER_SRC="/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2"
fi

if [ -n "$LOADER_SRC" ]; then
    cp "$LOADER_SRC" "$INITRD_DIR/lib64/ld-linux-x86-64.so.2"
    # Also symlink to /lib just in case
    ln -s /lib64/ld-linux-x86-64.so.2 "$INITRD_DIR/lib/ld-linux-x86-64.so.2"
else
    echo "ERROR: Could not find dynamic loader (ld-linux-x86-64.so.2) on host!"
    exit 1
fi

# 5. Fonts & XKB (kmscon needs these)
echo "Copying KMSCON modules/assets..."
# kmscon modules usually live in /usr/lib/kmscon or /usr/lib/x86_64-linux-gnu/kmscon
if [ -d /usr/lib/x86_64-linux-gnu/kmscon ]; then
    mkdir -p "$INITRD_DIR/usr/lib/x86_64-linux-gnu"
    cp -r /usr/lib/x86_64-linux-gnu/kmscon "$INITRD_DIR/usr/lib/x86_64-linux-gnu/"
elif [ -d /usr/lib/kmscon ]; then
    mkdir -p "$INITRD_DIR/usr/lib"
    cp -r /usr/lib/kmscon "$INITRD_DIR/usr/lib/"
fi

# XKB data (essential for input)
if [ -d /usr/share/X11/xkb ]; then
    mkdir -p "$INITRD_DIR/usr/share/X11"
    cp -r /usr/share/X11/xkb "$INITRD_DIR/usr/share/X11/"
fi
# XKB locale data (Fixes Compose file error)
if [ -d /usr/share/X11/locale ]; then
    mkdir -p "$INITRD_DIR/usr/share/X11"
    cp -r /usr/share/X11/locale "$INITRD_DIR/usr/share/X11/"
fi

# 5b. Harvest Recovery Tools (Phase 3)
echo "Harvesting Recovery Tools..."

# STATIC: TestDisk & PhotoRec
TESTDISK_DIR="$SCRIPT_DIR/../../build_system/downloads/testdisk"
if [ -d "$TESTDISK_DIR" ]; then
    cp "$TESTDISK_DIR/testdisk_static" "$INITRD_DIR/bin/testdisk"
    cp "$TESTDISK_DIR/photorec_static" "$INITRD_DIR/bin/photorec"
    chmod +x "$INITRD_DIR/bin/testdisk" "$INITRD_DIR/bin/photorec"
else
    echo "WARNING: TestDisk not found. Run 05_fetch_tools.sh first."
fi

# DYNAMIC: Tools from Host
LSBLK_BIN=$(which lsblk)
PARTED_BIN=$(which parted)
WPA_BIN=$(which wpa_supplicant)
FINDMNT_BIN=$(which findmnt)
BLKID_BIN=$(which blkid)
EFIBOOT_BIN=$(which efibootmgr)

if [ -f "$LSBLK_BIN" ]; then
    cp "$LSBLK_BIN" "$INITRD_DIR/bin/lsblk"
fi
if [ -f "$PARTED_BIN" ]; then
    cp "$PARTED_BIN" "$INITRD_DIR/bin/parted"
fi
if [ -f "$WPA_BIN" ]; then
    cp "$WPA_BIN" "$INITRD_DIR/sbin/wpa_supplicant"
    chmod +x "$INITRD_DIR/sbin/wpa_supplicant"
fi
if [ -f "$FINDMNT_BIN" ]; then
    cp "$FINDMNT_BIN" "$INITRD_DIR/bin/findmnt"
fi
if [ -f "$BLKID_BIN" ]; then
    cp "$BLKID_BIN" "$INITRD_DIR/bin/blkid"
fi
if [ -f "$EFIBOOT_BIN" ]; then
    cp "$EFIBOOT_BIN" "$INITRD_DIR/bin/efibootmgr"
fi

# Harvest Bash (Required for complex scripts)
BASH_BIN=$(which bash)
if [ -f "$BASH_BIN" ]; then
    cp "$BASH_BIN" "$INITRD_DIR/bin/bash"
    # Ensure standard path exists
    ln -s /bin/bash "$INITRD_DIR/usr/bin/bash" 2>/dev/null || true
fi

echo "Copying Tool Libraries..."
# Harvest libs for these new tools and bash
TOOL_LIBS=$(ldd "$LSBLK_BIN" "$PARTED_BIN" "$WPA_BIN" "$FINDMNT_BIN" "$BLKID_BIN" "$EFIBOOT_BIN" "$BASH_BIN" 2>/dev/null | grep "=> /" | awk '{print $3}' | sort -u)
for lib in $TOOL_LIBS; do
    cp -n -L "$lib" "$INITRD_DIR/lib/"
done

# 5c. Harvest Terminfo (Required for Ncurses/TestDisk)
echo "Harvesting Terminfo..."
mkdir -p "$INITRD_DIR/usr/share/terminfo/l" "$INITRD_DIR/usr/share/terminfo/x" "$INITRD_DIR/usr/share/terminfo/v"
# Copy Linux console definition
if [ -f /usr/share/terminfo/l/linux ]; then
    cp /usr/share/terminfo/l/linux "$INITRD_DIR/usr/share/terminfo/l/"
fi
# Copy Xterm and Xterm-256color
if [ -f /usr/share/terminfo/x/xterm ]; then
    cp /usr/share/terminfo/x/xterm "$INITRD_DIR/usr/share/terminfo/x/"
fi
if [ -f /usr/share/terminfo/x/xterm-256color ]; then
    cp /usr/share/terminfo/x/xterm-256color "$INITRD_DIR/usr/share/terminfo/x/"
fi
# Copy vt102 (common fallback)
if [ -f /usr/share/terminfo/v/vt102 ]; then
    cp /usr/share/terminfo/v/vt102 "$INITRD_DIR/usr/share/terminfo/v/"
fi

# 5d. Harvest Fonts (Multiple monospace fonts for Pango)
echo "Harvesting Fonts..."
mkdir -p "$INITRD_DIR/usr/share/fonts/truetype"
mkdir -p "$INITRD_DIR/etc/fonts"
mkdir -p "$INITRD_DIR/var/cache/fontconfig"

# Copy monospace font families
for FONT_DIR in dejavu liberation ubuntu noto; do
    if [ -d "/usr/share/fonts/truetype/$FONT_DIR" ]; then
        mkdir -p "$INITRD_DIR/usr/share/fonts/truetype/$FONT_DIR"
        # Copy only mono/monospace variants to save space
        cp /usr/share/fonts/truetype/$FONT_DIR/*[Mm]ono*.ttf "$INITRD_DIR/usr/share/fonts/truetype/$FONT_DIR/" 2>/dev/null || true
    fi
done

if [ -d /etc/fonts ]; then
    mkdir -p "$INITRD_DIR/etc/fonts"
    cp -r /etc/fonts/* "$INITRD_DIR/etc/fonts/" 2>/dev/null || true
fi

# Overwrite fonts.conf with a clean, minimal config for the initramfs
cat > "$INITRD_DIR/etc/fonts/fonts.conf" << 'FC_EOF'
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "fonts.dtd">
<fontconfig>
  <dir>/usr/share/fonts</dir>
  <cachedir>/var/cache/fontconfig</cachedir>
  <include ignore_missing="yes">conf.d</include>
</fontconfig>
FC_EOF

# Harvest fc-cache for font generation
if [ -f /usr/bin/fc-cache ]; then
    cp /usr/bin/fc-cache "$INITRD_DIR/bin/"
fi

# 6. Init Script (MODULAR)
echo "Installing Modular Init System..."

# Create structure
mkdir -p "$INITRD_DIR/lib"
mkdir -p "$INITRD_DIR/etc/boot.d"

# Copy Runner
cp "$SCRIPT_DIR/../../src/boot/init/init" "$INITRD_DIR/init"
chmod +x "$INITRD_DIR/init"

# Copy Utils
cp "$SCRIPT_DIR/../../src/boot/lib/boot_utils.sh" "$INITRD_DIR/lib/boot_utils.sh"

# Copy Modules
cp "$SCRIPT_DIR/../../src/boot/modules/"*.sh "$INITRD_DIR/etc/boot.d/"
chmod +x "$INITRD_DIR/etc/boot.d/"*.sh

# Create session wrapper (Wait, this is now in 30_hardware.sh module)
# We don't need to generate it here anymore!


# 5e. Harvest Essential Kernel Modules (CRITICAL for Hardware Support)
echo "Harvesting Kernel Modules..."
KERNEL_VER=$(uname -r)
MOD_DIR="/lib/modules/$KERNEL_VER"
INITRD_MOD_DIR="$INITRD_DIR/lib/modules/$KERNEL_VER"

mkdir -p "$INITRD_MOD_DIR"
# Copy modules.order and modules.builtin if they exist
cp "$MOD_DIR/modules.order" "$INITRD_MOD_DIR/" 2>/dev/null || true
cp "$MOD_DIR/modules.builtin" "$INITRD_MOD_DIR/" 2>/dev/null || true

# Helper to copy module directories
copy_module_dir() {
    local mod_path="$1"
    local src="$MOD_DIR/$mod_path"
    
    if [ -d "$src" ]; then
        # Create parent dir structure
        local parent=$(dirname "$mod_path")
        mkdir -p "$INITRD_MOD_DIR/$parent"
        cp -r "$src" "$INITRD_MOD_DIR/$parent/"
    else
        echo "WARNING: Module dir $src not found. Skipping."
    fi
}

# Copy essential categories
# Graphics & Framebuffer
copy_module_dir "kernel/drivers/gpu/drm"    # Graphics (VirtIO, QXL, Bochs, i915)
copy_module_dir "kernel/drivers/video"      # Framebuffer (fbdev)
# Virtualization
copy_module_dir "kernel/drivers/virtio"     # VirtIO Bus
copy_module_dir "kernel/drivers/block"      # VirtIO Blk
copy_module_dir "kernel/drivers/scsi"       # VirtIO SCSI
copy_module_dir "kernel/drivers/net"        # VirtIO Net
# Input
copy_module_dir "kernel/drivers/input"      # Input (Keyboard, Mouse)
copy_module_dir "kernel/drivers/hid"        # HID (USB Input)
copy_module_dir "kernel/drivers/usb/host"   # USB Host
# Storage
copy_module_dir "kernel/drivers/ata"        # SATA/AHCI
copy_module_dir "kernel/drivers/message/fusion" # VMware SCSI
copy_module_dir "kernel/drivers/nvme"       # NVMe
# Filesystems
copy_module_dir "kernel/fs/isofs"           # ISO9660
copy_module_dir "kernel/fs/overlayfs"       # OverlayFS
copy_module_dir "kernel/fs/squashfs"        # SquashFS
copy_module_dir "kernel/fs/fat"             # FAT/EFI
copy_module_dir "kernel/fs/nls"             # Charsets
# Libs
copy_module_dir "kernel/lib"                # CRC/Crypto libs

# Run depmod to generate dependency map
if command -v depmod >/dev/null; then
    echo "Generating module dependencies..."
    depmod -b "$INITRD_DIR" "$KERNEL_VER"
else
    echo "WARNING: depmod not found. Kernel modules may not load automatically."
fi

# 5f. Harvest Recovery & Network Tools
echo "Harvesting Recovery & Network Tools..."
bash "$SCRIPT_DIR/07_integrate_recovery_tools.sh"

# 7. Pack
echo "Packing initrd.img (gzip compressed)..."
cd "$INITRD_DIR"
# Force ownership to root:root (0:0) to reuse host files without permission issues
find . | cpio -H newc -o --owner=0:0 | gzip > "$DIST_DIR/initrd.img"
echo "Done."
