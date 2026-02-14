#!/bin/sh
# Module 00: Environment & Busybox

# 1. Install Busybox Symlinks IMMEDIATELY
/bin/busybox --install -s /bin
export PATH=/bin:/sbin:/usr/bin:/usr/sbin:/opt/python/bin

echo "Setting Environment..."
export LD_LIBRARY_PATH=/lib:/lib64:/usr/lib/x86_64-linux-gnu
export XKB_CONFIG_ROOT=/usr/share/X11/xkb
export TERMINFO=/usr/share/terminfo

echo "  [ OK ] Environment Setup Complete"
