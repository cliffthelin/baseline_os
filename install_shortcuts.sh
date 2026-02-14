#!/bin/bash
set -x

# Create directories
mkdir -p ~/.local/share/icons
mkdir -p ~/.local/share/applications
mkdir -p ~/.local/bin

# Copy icons
cp /home/cane/.gemini/antigravity/brain/05f8c8ef-a629-4735-90d7-23a96045d8dd/opencode_icon_1771056844769.png ~/.local/share/icons/opencode.png
cp /home/cane/.gemini/antigravity/brain/05f8c8ef-a629-4735-90d7-23a96045d8dd/agentzero_icon_1771056863099.png ~/.local/share/icons/agentzero.png

# Copy desktop files
cp opencode.desktop ~/.local/share/applications/
cp agentzero.desktop ~/.local/share/applications/

# Copy start script
cp start_agent_zero.sh ~/.local/bin/start_agent_zero
chmod +x ~/.local/bin/start_agent_zero

# Copy to Desktop if exists
if [ -d ~/Desktop ]; then
    cp opencode.desktop ~/Desktop/
    cp agentzero.desktop ~/Desktop/
    chmod +x ~/Desktop/opencode.desktop
    chmod +x ~/Desktop/agentzero.desktop
fi

echo "Shortcuts installed."
