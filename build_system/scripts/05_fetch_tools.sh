#!/bin/bash
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DOWNLOADS_DIR="$SCRIPT_DIR/../../build_system/downloads"
mkdir -p "$DOWNLOADS_DIR"

# 1. TestDisk & PhotoRec
TESTDISK_URL="https://www.cgsecurity.org/testdisk-7.2.linux26-x86_64.tar.bz2"
TESTDISK_ARCHIVE="$DOWNLOADS_DIR/testdisk-7.2.tar.bz2"
if [ ! -f "$TESTDISK_ARCHIVE" ]; then
    echo "Downloading TestDisk..."
    wget -O "$TESTDISK_ARCHIVE" "$TESTDISK_URL"
else
    echo "TestDisk archive present."
fi

# Extract
echo "Extracting TestDisk..."
mkdir -p "$DOWNLOADS_DIR/testdisk"
tar -xjf "$TESTDISK_ARCHIVE" -C "$DOWNLOADS_DIR/testdisk" --strip-components=1

# 2. GNU Ddrescue
echo "Fetching GNU Ddrescue..."
mkdir -p "$DOWNLOADS_DIR/ddrescue"
cd "$DOWNLOADS_DIR/ddrescue"

# Copy from local system (installed by make_iso.sh)
if [ -f "/usr/bin/ddrescue" ]; then
    echo "Copying local ddrescue binary..."
    cp /usr/bin/ddrescue .
else
    echo "Warning: /usr/bin/ddrescue not found. Skipping."
fi

echo "Done."
