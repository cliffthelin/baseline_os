#!/bin/bash
set -e

# --- 🚀 Baseline OS: Master One-Click ISO Builder ---
# This script prepares your host system, downloads all components,
# compiles the terminal engine, and packs the final bootable ISO.

PROJECT_ROOT=$(pwd)
DIST_DIR="$PROJECT_ROOT/dist"
ISO_DIR="$PROJECT_ROOT/build_system/work/iso_layout"

echo "=== 🛡️ Stage 0: Host Requirement Validation ==="
REQUIRED_TOOLS="meson ninja xorriso cpio wget curl mtools isolinux grub-mkstandalone dosfstools gpm"

# echo "Installing required system packages..."
# sudo apt-get update && sudo apt-get install -y \
#     python3-venv mtools xorriso cpio wget curl build-essential pkg-config \
#     libudev-dev libxkbcommon-dev libpixman-1-dev libfontconfig1-dev libpango1.0-dev \
#     isolinux syslinux-common grub-efi-amd64-bin dosfstools gddrescue

echo "Fixing permissions for build artifacts..."
mkdir -p "$PROJECT_ROOT/build_system/downloads" "$PROJECT_ROOT/build_system/work" "$PROJECT_ROOT/dist"
sudo chown -R $USER:$USER "$PROJECT_ROOT/build_system" "$PROJECT_ROOT/dist"

echo "=== 🐍 Stage 0.1: Python Virtual Environment ==="
VENV_DIR="$PROJECT_ROOT/.venv"
if [ ! -d "$VENV_DIR" ]; then
    echo "  Creating virtual environment in $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
fi

echo "  Activating virtual environment..."
source "$VENV_DIR/bin/activate"

echo "  Installing build tools (meson, ninja) into venv..."
pip install --upgrade pip
pip install meson ninja

echo "=== 📥 Stage 1: Fetching Remote Components ==="
# 1.1 Fetch Kernel
./build_system/scripts/01_fetch_robust_kernel.sh

# 1.2 Fetch Recovery Tools (ddrescue/testdisk)
./build_system/scripts/05_fetch_tools.sh

echo "=== 🏗️ Stage 2: Building Core Engine (Developer Mode) ==="
# This compiles KMSCON/Libtsm and updates the prebuilt folder
./build_system/scripts/06_build_and_test_kmscon.sh

echo "=== 📦 Stage 3: Packaging RAM Disk (Initrd) ==="
# This packs the app code, python, and recovery tools into initrd.img
./build_system/scripts/02_build_kmscon_initrd.sh

echo "=== 📀 Stage 4: Final ISO Packaging ==="
rm -rf "$ISO_DIR"
mkdir -p "$ISO_DIR/boot" "$ISO_DIR/isolinux"

# Copy Kernel & Initrd
cp "$DIST_DIR/boot/vmlinuz" "$ISO_DIR/boot/vmlinuz"
cp "$DIST_DIR/initrd.img" "$ISO_DIR/boot/initrd.img"

# Copy Isolinux Binaries
cp /usr/lib/ISOLINUX/isolinux.bin "$ISO_DIR/isolinux/"
cp /usr/lib/syslinux/modules/bios/ldlinux.c32 "$ISO_DIR/isolinux/"
cp /usr/lib/syslinux/modules/bios/libcom32.c32 "$ISO_DIR/isolinux/"
cp /usr/lib/syslinux/modules/bios/libutil.c32 "$ISO_DIR/isolinux/"
cp /usr/lib/syslinux/modules/bios/vesamenu.c32 "$ISO_DIR/isolinux/"

# Create Isolinux Config with auto video mode detection
cat > "$ISO_DIR/isolinux/isolinux.cfg" << 'EOF'
UI vesamenu.c32
PROMPT 0
TIMEOUT 50
DEFAULT baseline

MENU TITLE Baseline OS: Forensic & Recovery
MENU COLOR border       30;44      #ffffffff #00000000 std
MENU COLOR title        1;36;44    #ffffffff #00000000 std
MENU COLOR sel          7;37;40    #ff000000 #ffffffff all

LABEL baseline
    MENU LABEL Start Baseline OS (Auto Detect)
    KERNEL /boot/vmlinuz
    APPEND initrd=/boot/initrd.img console=ttyS0 console=tty0 rdinit=/init vga=792

LABEL baseline-safe
    MENU LABEL Safe Mode (1024x768)
    KERNEL /boot/vmlinuz
    APPEND initrd=/boot/initrd.img console=ttyS0 console=tty0 rdinit=/init nomodeset video=1024x768

LABEL baseline-1280x1024
    MENU LABEL Force 1280x1024 Mode
    KERNEL /boot/vmlinuz
    APPEND initrd=/boot/initrd.img console=ttyS0 console=tty0 rdinit=/init video=1280x1024

LABEL baseline-1024x768
    MENU LABEL Force 1024x768 Mode
    KERNEL /boot/vmlinuz
    APPEND initrd=/boot/initrd.img console=ttyS0 console=tty0 rdinit=/init video=1024x768

LABEL baseline-1080p
    MENU LABEL Force 1080p Mode
    KERNEL /boot/vmlinuz
    APPEND initrd=/boot/initrd.img console=ttyS0 console=tty0 rdinit=/init video=1920x1080

LABEL baseline-720p
    MENU LABEL Force 720p Mode
    KERNEL /boot/vmlinuz
    APPEND initrd=/boot/initrd.img console=ttyS0 console=tty0 rdinit=/init video=1280x720
EOF

echo "=== 🛠️ Stage 4.1: UEFI Bootloader Preparation ==="
mkdir -p "$ISO_DIR/EFI/BOOT" "$ISO_DIR/boot/grub"

# Create a standalone GRUB config for UEFI with auto detection
cat > "$ISO_DIR/boot/grub/grub.cfg" << 'EOF'
set timeout=5
set default=0
set gfxmode=3840x2160,1920x1080,1920x1200,1600x1200,1280x1024,1024x768,auto
set gfxpayload=keep

# Try to set up graphics
insmod all_video
insmod gfxterm
terminal_output gfxterm

menuentry "Baseline OS: Forensic & Recovery (Auto Detect)" {
    search --file --set=root /boot/vmlinuz
    linux /boot/vmlinuz console=ttyS0 console=tty0 rdinit=/init
    initrd /boot/initrd.img
}

menuentry "Baseline OS: Safe Mode (1024x768)" {
    search --file --set=root /boot/vmlinuz
    linux /boot/vmlinuz console=ttyS0 console=tty0 rdinit=/init nomodeset video=1024x768
    initrd /boot/initrd.img
}

menuentry "Baseline OS: Force 1280x1024" {
    set gfxpayload=1280x1024x32
    search --file --set=root /boot/vmlinuz
    linux /boot/vmlinuz console=ttyS0 console=tty0 rdinit=/init video=1280x1024
    initrd /boot/initrd.img
}

menuentry "Baseline OS: Force 1024x768" {
    set gfxpayload=1024x768x32
    search --file --set=root /boot/vmlinuz
    linux /boot/vmlinuz console=ttyS0 console=tty0 rdinit=/init video=1024x768
    initrd /boot/initrd.img
}

menuentry "Baseline OS: Force 1080p" {
    set gfxpayload=1920x1080x32
    search --file --set=root /boot/vmlinuz
    linux /boot/vmlinuz console=ttyS0 console=tty0 rdinit=/init video=1920x1080
    initrd /boot/initrd.img
}

menuentry "Baseline OS: Force 720p" {
    set gfxpayload=1280x720x32
    search --file --set=root /boot/vmlinuz
    linux /boot/vmlinuz console=ttyS0 console=tty0 rdinit=/init video=1280x720
    initrd /boot/initrd.img
}
EOF

# Generate BOOTX64.EFI
echo "  Generating BOOTX64.EFI standalone loader..."
grub-mkstandalone -O x86_64-efi \
    -o "$ISO_DIR/EFI/BOOT/BOOTX64.EFI" \
    "boot/grub/grub.cfg=$ISO_DIR/boot/grub/grub.cfg"

# Create a small FAT image for UEFI boot (as required by some firmware)
echo "  Creating efi.img for hybrid boot..."
dd if=/dev/zero of="$ISO_DIR/boot/grub/efi.img" bs=1M count=16
mkfs.vfat "$ISO_DIR/boot/grub/efi.img"
mmd -i "$ISO_DIR/boot/grub/efi.img" ::/EFI
mmd -i "$ISO_DIR/boot/grub/efi.img" ::/EFI/BOOT
mcopy -i "$ISO_DIR/boot/grub/efi.img" "$ISO_DIR/EFI/BOOT/BOOTX64.EFI" ::/EFI/BOOT/BOOTX64.EFI

# Pack the ISO
FINAL_ISO="$DIST_DIR/baseline_os.iso"
echo "Running xorriso to generate $FINAL_ISO..."

xorriso -as mkisofs \
    -o "$FINAL_ISO" \
    -isohybrid-mbr $(find /usr/lib -name isohdpfx.bin | head -n 1) \
    -b isolinux/isolinux.bin \
    -c isolinux/boot.cat \
    -no-emul-boot -boot-load-size 4 -boot-info-table \
    -eltorito-alt-boot \
    -e boot/grub/efi.img \
    -no-emul-boot \
    -isohybrid-gpt-basdat \
    -R -J -V "BASELINE_OS" "$ISO_DIR"

echo ""
echo "✅ SUCCESS: Baseline OS ISO is ready!"
echo "📍 Location: $FINAL_ISO"
echo "--------------------------------------------------------"
echo "You can now flash this to a USB drive using 'dd' or balenaEtcher."
echo "--------------------------------------------------------"
