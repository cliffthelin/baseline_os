#!/bin/bash
# run_virtualbox.sh
# Creates and launches a VirtualBox VM for Baseline OS testing.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
ISO_PATH="$PROJECT_ROOT/dist/baseline_os.iso"
VM_NAME="BaselineOS_Test"

if [ ! -f "$ISO_PATH" ]; then
    echo "❌ ISO not found at $ISO_PATH"
    exit 1
fi

if ! command -v VBoxManage &> /dev/null; then
    echo "❌ VirtualBox not found. Please install it with: sudo apt install virtualbox"
    exit 1
fi

# Check if VM exists
if VBoxManage list vms | grep -q "\"$VM_NAME\""; then
    echo "✅ VM '$VM_NAME' already exists."
else
    echo "🔨 Creating new VM '$VM_NAME'..."
    # Create VM
    VBoxManage createvm --name "$VM_NAME" --ostype "Linux_64" --register
    
    # Configure Hardware
    VBoxManage modifyvm "$VM_NAME" \
        --memory 4096 --vram 128 \
        --cpus 2 \
        --graphicscontroller vmsvga \
        --nic1 nat \
        --audio none \
        --usb on --usbehci on

    # Create Storage Controller
    VBoxManage storagectl "$VM_NAME" --name "SATA Controller" --add sata --controller IntelAhci
    
    # Attach ISO
    VBoxManage storageattach "$VM_NAME" --storagectl "SATA Controller" \
        --port 0 --device 0 --type dvddrive --medium "$ISO_PATH"
        
    echo "✅ VM Created."
fi

# Ensure ISO is mounted/updated (in case of re-build)
echo "🔄 Updating ISO image..."
# Force unmount first just in case
VBoxManage storageattach "$VM_NAME" --storagectl "SATA Controller" \
    --port 0 --device 0 --type dvddrive --medium "emptydrive" 2>/dev/null || true

VBoxManage storageattach "$VM_NAME" --storagectl "SATA Controller" \
    --port 0 --device 0 --type dvddrive --medium "$ISO_PATH"

echo "🚀 Launching VirtualBox..."
VBoxManage startvm "$VM_NAME" --type gui
