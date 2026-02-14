#!/bin/bash
set -e

# --- 🔧 Baseline OS: Quick ISO Fixer ---
# This script adds hybrid boot support to an existing ISO without full rebuild.
# It creates a NEW fixed ISO file.

PROJECT_ROOT=$(pwd)
ORIGINAL_ISO="$PROJECT_ROOT/dist/baseline_os.iso"
FIXED_ISO="$PROJECT_ROOT/dist/baseline_os_fixed.iso"

if [ ! -f "$ORIGINAL_ISO" ]; then
    echo "❌ ERROR: Original ISO not found at $ORIGINAL_ISO"
    exit 1
fi

echo "=== 🛠️ Fixing ISO Hybrid Boot Structure ==="

# Check for required tools
if ! command -v xorriso &> /dev/null; then
    echo "❌ ERROR: xorriso not found. Install with: sudo apt install xorriso"
    exit 1
fi

# Check for isohdpfx.bin (MBR code)
MBR_BIN="/usr/lib/ISOLINUX/isohdpfx.bin"
if [ ! -f "$MBR_BIN" ]; then
    echo "❌ ERROR: isohdpfx.bin not found. Install with: sudo apt install isolinux"
    exit 1
fi

echo "  Original ISO: $ORIGINAL_ISO"
echo "  Fixed ISO: $FIXED_ISO"
echo ""

# Extract the ISO
WORK_DIR=$(mktemp -d)
echo "  Extracting ISO to $WORK_DIR..."
xorriso -osirrox on -indev "$ORIGINAL_ISO" -extract / "$WORK_DIR"

# Check if EFI boot image exists
EFI_IMG="$WORK_DIR/boot/grub/efi.img"
HAS_EFI=false

if [ -f "$EFI_IMG" ]; then
    echo "  ✓ EFI boot image found"
    HAS_EFI=true
else
    echo "  ⚠ No EFI boot image found - creating BIOS-only hybrid ISO"
    # Remove potential empty directories that might cause issues
    rm -rf "$WORK_DIR/EFI" "$WORK_DIR/boot/grub" 2>/dev/null || true
fi

echo "  Repacking with hybrid MBR..."

if [ "$HAS_EFI" = true ]; then
    # Full hybrid BIOS/UEFI ISO
    xorriso -as mkisofs \
        -o "$FIXED_ISO" \
        -isohybrid-mbr "$MBR_BIN" \
        -b isolinux/isolinux.bin \
        -c isolinux/boot.cat \
        -no-emul-boot -boot-load-size 4 -boot-info-table \
        -eltorito-alt-boot \
        -e boot/grub/efi.img \
        -no-emul-boot \
        -isohybrid-gpt-basdat \
        -R -J -V "BASELINE_OS" "$WORK_DIR"
else
    # BIOS-only hybrid ISO (still works on most systems including UEFI with CSM)
    xorriso -as mkisofs \
        -o "$FIXED_ISO" \
        -isohybrid-mbr "$MBR_BIN" \
        -b isolinux/isolinux.bin \
        -c isolinux/boot.cat \
        -no-emul-boot -boot-load-size 4 -boot-info-table \
        -R -J -V "BASELINE_OS" "$WORK_DIR"
fi

# Cleanup
rm -rf "$WORK_DIR"

echo ""
echo "✅ SUCCESS: Fixed ISO created!"
echo "📍 Location: $FIXED_ISO"
if [ "$HAS_EFI" = false ]; then
    echo ""
    echo "⚠️  NOTE: This is a BIOS/Legacy boot ISO."
    echo "   For pure UEFI systems, you may need to:"
    echo "   1. Enable 'CSM' or 'Legacy Boot' in BIOS settings, OR"
    echo "   2. Rebuild with: sudo ./make_iso.sh (for full UEFI support)"
fi
echo ""
echo "You can now flash this to a USB drive with:"
echo "  sudo dd if=$FIXED_ISO of=/dev/sdX bs=4M status=progress && sync"
echo "  (Replace /dev/sdX with your actual USB device)"
echo ""
echo "Or use balenaEtcher with the fixed ISO."
