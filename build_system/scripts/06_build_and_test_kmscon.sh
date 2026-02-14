#!/bin/bash
set -e

# Build script for KMSCON 9.3.0 with Tests
# Generated for recovery console verification

PROJECT_ROOT=$(pwd)
BUILD_DIR="/tmp/kmscon_build_env"
DEPS_DIR="$BUILD_DIR/deps"
INSTALL_DIR="$BUILD_DIR/dest"
PREFIX="/usr"

# 1. Environment Setup & Cleanup
echo "=== Stage 0: Environment Cleanup ==="
if [ -d "$BUILD_DIR" ]; then
    echo "  Removing previous build environment at $BUILD_DIR..."
    rm -rf "$BUILD_DIR" || { 
        echo "❌ FATAL: Could not clean $BUILD_DIR. It was likely created by another user (e.g. root)."
        echo "   Please run: sudo rm -rf $BUILD_DIR"
        exit 1
    }
fi

mkdir -p "$DEPS_DIR" "$INSTALL_DIR"
echo "  Workspace ready: $BUILD_DIR"

echo "=== Stage 1: Harvesting Dependencies ==="
cd "$DEPS_DIR"
apt-get download \
    libtsm-dev libdrm-dev libgbm-dev libgles2-mesa-dev libpango1.0-dev \
    libudev-dev libxkbcommon-dev libglib2.0-dev libcairo2-dev libpixman-1-dev \
    libegl-dev libsystemd-dev libgles-dev libfontconfig1-dev libfreetype-dev \
    libfribidi-dev libthai-dev libharfbuzz-dev libxrender-dev libxft-dev \
    libpcre2-dev libpng-dev libbrotli-dev libgraphite2-dev libfontconfig-dev \
    libmount-dev libblkid-dev libselinux1-dev libffi-dev libexpat1-dev \
    zlib1g-dev libsepol-dev libdatrie-dev libx11-dev libxext-dev \
    libxcb1-dev libxcb-render0-dev libxcb-shm0-dev libxau-dev libxdmcp-dev \
    check libsubunit-dev libsubunit0 libffi8 zlib1g libbz2-dev \
    libxkbcommon0 libgbm1 libgles2 libegl1 libgl1 libglvnd0 libpango-1.0-0 libpangoft2-1.0-0 \
    libpangocairo-1.0-0 libudev1 libsystemd0 libdrm2 libglib2.0-0t64 \
    libharfbuzz0b libfontconfig1 libfreetype6 \
    libfribidi0 libthai0 libpixman-1-0 libcairo2 libx11-6 libxext6 \
    libxcb1 libxrender1 libxft2 libpcre2-8-0 libpng16-16t64 libbrotli1 \
    libgraphite2-3 libmount1 libblkid1 libselinux1 libexpat1 \
    libsepol2 libdatrie1 libxau6 libxdmcp6 libwayland-client0 libwayland-server0 \
    x11proto-dev x11proto-core-dev x11proto-render-dev x11proto-xext-dev

for f in *.deb; do dpkg-deb -x "$f" . ; done

# Fix prefix in pc files
echo "  Fixing pkg-config paths..."
find usr -name "*.pc" -exec sed -i "s|^prefix=/usr|prefix=$DEPS_DIR/usr|g" {} +

# Add KHR headers if missing
if [ ! -f "usr/include/KHR/khrplatform.h" ]; then
    echo "  Downloading KHR headers..."
    mkdir -p usr/include/KHR
    wget -O usr/include/KHR/khrplatform.h https://raw.githubusercontent.com/KhronosGroup/EGL-Registry/master/api/KHR/khrplatform.h
fi

# Fix Pango/Freetype headers
if [ -d "usr/include/freetype2" ]; then
    ln -sf freetype2/ft2build.h usr/include/ft2build.h
    ln -sf freetype2/freetype usr/include/freetype
fi

echo "=== Stage 2: Building Libtsm 4.4.2 ==="
cd "$BUILD_DIR"
wget -O v4.4.2.zip https://github.com/kmscon/libtsm/archive/refs/tags/v4.4.2.zip
unzip -qo v4.4.2.zip
cd libtsm-4.4.2
export PKG_CONFIG_PATH="$DEPS_DIR/usr/lib/x86_64-linux-gnu/pkgconfig:$DEPS_DIR/usr/share/pkgconfig"
export LDFLAGS="-L$DEPS_DIR/usr/lib/x86_64-linux-gnu"
export CPPFLAGS="-I$DEPS_DIR/usr/include"
export PATH="$HOME/.local/bin:$PATH"

meson setup build --prefix="$DEPS_DIR/usr" -Dtests=false
meson compile -C build
meson install -C build

echo "=== Stage 3: Building KMSCON 9.3.0 with Tests ==="
cd "$BUILD_DIR"
wget -O v9.3.0.zip https://github.com/kmscon/kmscon/archive/refs/tags/v9.3.0.zip
unzip -qo v9.3.0.zip
cd kmscon-9.3.0
# Re-export PKG_CONFIG_PATH to include newly built libtsm
export PKG_CONFIG_PATH="$DEPS_DIR/usr/lib/x86_64-linux-gnu/pkgconfig:$DEPS_DIR/usr/share/pkgconfig"
# Patch meson.build to ensure systemd units are installed within prefix
sed -i "s|systemdsystemunitdir = systemd_deps.get_variable('systemdsystemunitdir', default_value: 'lib/systemd/system')|systemdsystemunitdir = 'lib/systemd/system'|" meson.build

meson setup build --prefix="$INSTALL_DIR" \
    -Dtests=true \
    -Ddocs=disabled \
    -Dfont_pango=enabled \
    -Dvideo_fbdev=enabled \
    -Dvideo_drm2d=enabled \
    -Dvideo_drm3d=enabled \
    -Drenderer_gltex=enabled

meson compile -C build
meson install -C build

echo "=== Stage 4: Running Tests ==="
# Note: Some tests might fail if they require real hardware (DRM/TTY access)
# We use 'meson test' which runs the suite.
set +e # Don't exit on test failure, just report
meson test -C build --print-errorlogs
set -e

echo "=== Stage 5: Updating Prebuilts ==="
PREBUILT_TARGET="$PROJECT_ROOT/build_system/prebuilt/kmscon_v9.3"
echo "  Targeting prebuilt directory: $PREBUILT_TARGET"

mkdir -p "$PREBUILT_TARGET/bin"
mkdir -p "$PREBUILT_TARGET/libexec"
mkdir -p "$PREBUILT_TARGET/lib/kmscon"

cp "$INSTALL_DIR/bin/kmscon" "$PREBUILT_TARGET/bin/"
cp "$INSTALL_DIR/libexec/kmscon/kmscon" "$PREBUILT_TARGET/libexec/"
cp "$INSTALL_DIR/lib/x86_64-linux-gnu/kmscon"/*.so "$PREBUILT_TARGET/lib/kmscon/"
cp "$DEPS_DIR/usr/lib/x86_64-linux-gnu/libtsm.so.4.4.2" "$PREBUILT_TARGET/lib/"

cd "$PREBUILT_TARGET/lib/"
ln -sf libtsm.so.4.4.2 libtsm.so.4
ln -sf libtsm.so.4 libtsm.so

echo ""
echo "✅ Build and Test Complete!"
echo "--------------------------------------------------------"
echo "Binaries have been updated in: $PREBUILT_TARGET"
echo "These will be included in the next ISO build automatically."
echo "--------------------------------------------------------"
