#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DIST_DIR="$SCRIPT_DIR/../../dist"
LEGACY_DIR="$SCRIPT_DIR/../../build_system_legacy"
INITRD_DIR="$SCRIPT_DIR/../../build_system/work/initramfs"

mkdir -p "$INITRD_DIR/bin" "$INITRD_DIR/sbin" "$INITRD_DIR/lib" "$DIST_DIR"

echo "Reusing compiled busybox from legacy build (it was good)..."
cp "$LEGACY_DIR/../dist/busybox/busybox" "$INITRD_DIR/bin/busybox"
chmod +x "$INITRD_DIR/bin/busybox"

echo "Copying Python (Static)..."
mkdir -p "$INITRD_DIR/opt"
cp -r "$DIST_DIR/python" "$INITRD_DIR/opt/python"

echo "Copying App..."
mkdir -p "$INITRD_DIR/app"
cp -r "$SCRIPT_DIR/../../src"/* "$INITRD_DIR/app/"

echo "Copying fbterm and gpm for 256-color + mouse support..."
cp /usr/bin/fbterm "$INITRD_DIR/bin/"
cp /usr/sbin/gpm "$INITRD_DIR/sbin/"
chmod +x "$INITRD_DIR/bin/fbterm" "$INITRD_DIR/sbin/gpm"

echo "Copying shared libraries for fbterm..."
LIBS=(
    /lib/x86_64-linux-gnu/libfreetype.so.6
    /lib/x86_64-linux-gnu/libfontconfig.so.1
    /lib/x86_64-linux-gnu/libx86.so.1
    /lib/x86_64-linux-gnu/libstdc++.so.6
    /lib/x86_64-linux-gnu/libz.so.1
    /lib/x86_64-linux-gnu/libbz2.so.1.0
    /lib/x86_64-linux-gnu/libpng16.so.16
    /lib/x86_64-linux-gnu/libbrotlidec.so.1
    /lib/x86_64-linux-gnu/libexpat.so.1
    /lib/x86_64-linux-gnu/libm.so.6
    /lib/x86_64-linux-gnu/libgcc_s.so.1
    /lib/x86_64-linux-gnu/libbrotlicommon.so.1
    /lib/x86_64-linux-gnu/libc.so.6
    /lib/x86_64-linux-gnu/libgpm.so.2
)
for lib in "${LIBS[@]}"; do
    if [ -f "$lib" ]; then
        cp "$lib" "$INITRD_DIR/lib/"
    fi
done

# Copy dynamic linker to /lib64 (required path for dynamically linked binaries)
mkdir -p "$INITRD_DIR/lib64"
cp /lib64/ld-linux-x86-64.so.2 "$INITRD_DIR/lib64/"

# Copy fontconfig config and a basic font
mkdir -p "$INITRD_DIR/etc/fonts" "$INITRD_DIR/usr/share/fonts"
cp -r /etc/fonts/fonts.conf "$INITRD_DIR/etc/fonts/" 2>/dev/null || true
# Copy a monospace font for fbterm
if [ -f /usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf ]; then
    mkdir -p "$INITRD_DIR/usr/share/fonts/truetype/dejavu"
    cp /usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf "$INITRD_DIR/usr/share/fonts/truetype/dejavu/"
fi

# CRITICAL: Copy fbterm terminfo for 256-color support
# Without this, apps can't detect fbterm's 256-color capability!
echo "Copying fbterm terminfo..."
mkdir -p "$INITRD_DIR/usr/share/terminfo/f"
cp /usr/share/terminfo/f/fbterm "$INITRD_DIR/usr/share/terminfo/f/"
# Also copy xterm-256color as fallback
mkdir -p "$INITRD_DIR/usr/share/terminfo/x"
cp /usr/share/terminfo/x/xterm-256color "$INITRD_DIR/usr/share/terminfo/x/" 2>/dev/null || true

echo "Creating Python Launcher..."
cat > "$INITRD_DIR/bin/launcher.py" << 'LAUNCHER_EOF'
import os
import sys
import time

TTY_DEV = "/dev/tty1"

def log(msg):
    with open("/dev/console", "w") as f:
        f.write(f"[LAUNCHER] {msg}\n")

log(f"Starting launcher for {sys.argv[1]}...")

try:
    # Open TTY1 directly
    fd = os.open(TTY_DEV, os.O_RDWR)
    log(f"Opened {TTY_DEV} (fd={fd})")
except Exception as e:
    log(f"Failed to open {TTY_DEV}: {e}")
    sys.exit(1)

# Direct file descriptors 0, 1 to TTY1
# But capture stderr (fd 2) to a log file for debugging
os.dup2(fd, 0)
os.dup2(fd, 1)

# Open log for stderr
err_fd = os.open("/tmp/fbterm_debug.log", os.O_WRONLY | os.O_CREAT | os.O_APPEND)
os.dup2(err_fd, 2)
os.close(err_fd)

if fd > 2:
    os.close(fd)

# Execute fbterm
# Pass all remaining arguments to fbterm command
cmd = ["/bin/fbterm", "--verbose", "--"] + sys.argv[1:]
log(f"Exec: {cmd}")

try:
    os.execv(cmd[0], cmd)
except Exception as e:
    log(f"Exec failed: {e}")
    sys.exit(1)
LAUNCHER_EOF
chmod +x "$INITRD_DIR/bin/launcher.py"

echo "Creating Init Script..."
cat > "$INITRD_DIR/init" << 'EOF'
#!/bin/busybox sh
/bin/busybox echo "--- INIT STARTED ---"
/bin/busybox mkdir -p /proc /sys /dev /tmp /var /run
/bin/busybox mount -t proc none /proc
/bin/busybox mount -t sysfs none /sys
/bin/busybox mount -t devtmpfs none /dev

# Setup Environment
export PATH=/bin:/sbin:/opt/python/bin
export LD_LIBRARY_PATH=/lib
export PYTHONPATH=/app
export TERM=fbterm
export TERMINFO=/usr/share/terminfo
export HOME=/root

# Reset terminal properly (DISABLED DEBUG)
# /bin/busybox stty sane
# /bin/busybox clear
# printf '\033[H\033[2J'

# Detect terminal size from framebuffer console
TERM_SIZE=$(/bin/busybox stty size 2>/dev/null)
if [ -n "$TERM_SIZE" ]; then
    LINES=$(echo $TERM_SIZE | /bin/busybox cut -d' ' -f1)
    COLUMNS=$(echo $TERM_SIZE | /bin/busybox cut -d' ' -f2)
else
    COLUMNS=80
    LINES=25
fi
export COLUMNS LINES

/bin/busybox echo "Terminal: ${COLUMNS}x${LINES}"

# Start GPM for mouse support (DISABLED: Suspected conflict with fbterm initialization)
/bin/busybox echo "Starting GPM mouse daemon... (SKIPPED)"
# /sbin/gpm -m /dev/input/mice -t imps2 2>/dev/null &

/bin/busybox echo "Checking Fonts..."
#/usr/bin/fc-list 2>/dev/null || echo "fc-list failed"

# Explicitly force font configuration
/bin/busybox echo "Checking Framebuffer /dev/fb0..."
if [ -e /dev/fb0 ]; then
    /bin/busybox echo "FB0 exists:"
    /bin/busybox ls -l /dev/fb0
    /bin/busybox echo "Driver:"
    /bin/busybox cat /proc/fb
    /bin/busybox echo "FB Name:"
    /bin/busybox cat /sys/class/graphics/fb0/name
    
    # Log to debug file for persistence/visibility
    /bin/busybox echo "--- FB INFO ---" > /tmp/fbterm_debug.log
    /bin/busybox cat /sys/class/graphics/fb0/name >> /tmp/fbterm_debug.log 2>&1
    /bin/busybox cat /proc/fb >> /tmp/fbterm_debug.log 2>&1
    /bin/busybox echo "--- END FB INFO ---" >> /tmp/fbterm_debug.log

    /bin/busybox echo "PERFORMING NOISE TEST (1s)..."
    /bin/busybox echo "You should see colored static/snow now."
    /bin/busybox dd if=/dev/urandom of=/dev/fb0 bs=1024 count=1000 2>/dev/null
    /bin/busybox sleep 2
    /bin/busybox clear
    /bin/busybox echo "Noise test complete."
else
    /bin/busybox echo "CRITICAL: /dev/fb0 MISSING!"
fi

# Pure Binary Test
/bin/busybox echo "Launching SIMPLE TEXT TEST (manual tty2)..."
/bin/busybox timeout 15 /bin/busybox setsid /bin/busybox sh -c "exec /bin/fbterm --verbose -- /bin/busybox sh -c \"echo -e '\033[1;32mHELLO FBTERM\033[0m'; ls -l /; sleep 5\" <> /dev/tty2 >&0 2>&1"

/bin/busybox echo "Launch Diagnose..."
/bin/busybox timeout 15 /bin/busybox setsid /bin/busybox sh -c "exec /bin/fbterm --verbose --font-names=\"DejaVu Sans Mono\" --font-size=16 -- /opt/python/bin/python3 /app/diagnose_colors.py <> /dev/tty2 >&0 2>&1"

/bin/busybox echo "--- FBTERM DEBUG LOG ---"
if [ -f /tmp/fbterm_debug.log ]; then
    /bin/busybox cat /tmp/fbterm_debug.log
else
    /bin/busybox echo "No fbterm log file created."
fi
/bin/busybox echo "--- OPENVT LOG ---"
if [ -f /tmp/openvt.log ]; then
    /bin/busybox cat /tmp/openvt.log
else
    /bin/busybox echo "No openvt log file created."
fi
/bin/busybox echo "--- END LOG ---"

/bin/busybox echo "Press ENTER to continue..."
read junk

/bin/busybox echo "Diagnostics Complete."

/bin/busybox echo "Checking if Python ran..."
if [ -f /tmp/python_check.log ]; then
    /bin/busybox cat /tmp/python_check.log
else
    /bin/busybox echo "Python execution marker NOT found!"
fi

/bin/busybox echo "Press ENTER to continue..."
read junk

/bin/busybox echo "System halted. Press ENTER."
read junk
export TERM=xterm-256color
exec /bin/busybox setsid /bin/busybox cttyhack /opt/python/bin/python3 /app/baseline.py
EOF
chmod +x "$INITRD_DIR/init"

echo "Packing..."
cd "$INITRD_DIR"
find . | cpio -H newc -o > "$DIST_DIR/initrd.img"
