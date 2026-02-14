#!/bin/bash
# run_gnome_boxes.sh
# Launches GNOME Boxes with the ISO pre-selected.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
ISO_PATH="$PROJECT_ROOT/dist/baseline_os.iso"

if [ ! -f "$ISO_PATH" ]; then
    echo "ISO not found at $ISO_PATH"
    exit 1
fi

echo "🚀 Launching GNOME Boxes..."
echo "Please complete the setup wizard in the window that opens."

# gnome-boxes can take an ISO path argument to start the wizard
gnome-boxes "$ISO_PATH"
