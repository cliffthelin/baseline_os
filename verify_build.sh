#!/bin/bash
# verify_build.sh
# Forces a clean build of the Initramfs and VERIFIES the code is actually inside.

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST_DIR="$PROJECT_ROOT/dist"
INITRD_IMG="$DIST_DIR/initrd.img"
EXPECTED_MARKER="BOOT MARKER: V6"

echo "=== 1. Cleaning Old Artifacts ==="
if [ -f "$INITRD_IMG" ]; then
    echo "Deleting old $INITRD_IMG..."
    rm "$INITRD_IMG"
fi

echo "=== 2. Running Build Script ==="
# We call the specific initrd builder to save time (don't need full ISO for this test)
"$PROJECT_ROOT/build_system/scripts/02_build_kmscon_initrd.sh"

echo "=== 3. Verifying Build Content ==="
if [ ! -f "$INITRD_IMG" ]; then
    echo "❌ FATAL: Build script finished but $INITRD_IMG is missing!"
    exit 1
fi

echo "Unpacking initrd to check for marker..."
TMP_CHECK_DIR=$(mktemp -d)
cd "$TMP_CHECK_DIR"
zcat "$INITRD_IMG" | cpio -id --quiet

if grep -Fq "$EXPECTED_MARKER" init; then
    echo ""
    echo "✅ SUCCESS: The new code is present in the image."
    echo "   Found marker: '$EXPECTED_MARKER' in /init"
    echo ""
    echo "You can now run 'sudo ./make_iso.sh' to package the final ISO,"
    echo "or if you just need the initrd, it is ready at $INITRD_IMG"
else
    echo ""
    echo "❌ FAILURE: The image was built, but it contains OLD CODE."
    echo "   The marker '$EXPECTED_MARKER' was NOT found in /init."
    echo "   This implies the source file at $PROJECT_ROOT/src/boot/init/init"
    echo "   is not being copied correctly."
fi

# Cleanup
rm -rf "$TMP_CHECK_DIR"
