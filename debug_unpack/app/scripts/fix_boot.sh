#!/bin/bash
# =============================================================================
# Baseline OS: Boot Repair Wizard
# =============================================================================

# Determine script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Source libraries
# Note: libs are in ./lib relative to this script
source "${SCRIPT_DIR}/lib/common.sh"
source "${SCRIPT_DIR}/lib/mount_manager.sh"
source "${SCRIPT_DIR}/grub_repair.sh"
source "${SCRIPT_DIR}/efi_repair.sh"

export BOOT_ASSIST_UI_MODE="text" # Force text mode for simplicity in the wrapper

header "Automated Boot Repair"

# Check dependencies
check_sudo # In initramfs this is a no-op due to our patch

# 1. Scan for Linux Partitions
section "Scanning for Linux Partitions"

# Use mapfile (bash) to read likely partitions
# Looking for ext4, btrfs, xfs
# Exclude known small partitions or non-fs
likely_parts=$(lsblk -rn -o NAME,FSTYPE,SIZE,LABEL,TYPE | grep -E "part|lvm" | grep -E "ext4|btrfs|xfs")

if [[ -z "$likely_parts" ]]; then
    error "No Linux partitions found!"
    read -p "Press Enter to exit..."
    exit 1
fi

declare -a candidates
declare -a display_list
i=0

while read -r line; do
    name=$(echo "$line" | awk '{print $1}')
    fstype=$(echo "$line" | awk '{print $2}')
    size=$(echo "$line" | awk '{print $3}')
    label=$(echo "$line" | awk '{print $4}')
    
    dev="/dev/$name"
    candidates+=("$dev")
    
    # Check if we can peek at os-release without full mount? 
    # Hard to do safely without mounting. We'll just list them.
    display_list+=("$dev ($fstype, $size) ${label}")
    ((i++))
done <<< "$likely_parts"

echo "Found the following candidates:"
for ((j=0; j<${#candidates[@]}; j++)); do
    echo "  $((j+1))) ${display_list[$j]}"
done

echo ""
echo "Enter the number of the partition containing the OS to repair."
read -p "Selection [1-${#candidates[@]}]: " selection

if [[ ! "$selection" =~ ^[0-9]+$ ]] || (( selection < 1 || selection > ${#candidates[@]} )); then
    error "Invalid selection."
    exit 1
fi

TARGET_DEV="${candidates[$((selection-1))]}"
info "Selected: $TARGET_DEV"

# 2. Prepare Environment
section "Preparing Target"

# Clean up any previous mounts
unmount_target 2>/dev/null || true

if ! mount_target "$TARGET_DEV"; then
    die "Failed to mount target. Cannot proceed."
fi

# Check if it looks like a Linux root
if [[ ! -f "$BOOT_ASSIST_TARGET/etc/os-release" ]]; then
    warn "This partition does not look like a Linux root filesystem (/etc/os-release missing)."
    if ! confirm "Proceed anyway?" "n"; then
        unmount_target
        exit 1
    fi
else
    os_name=$(get_os_pretty_name "$BOOT_ASSIST_TARGET")
    success "Identified OS: $os_name"
fi

# Setup bind mounts
if ! setup_bind_mounts; then
    die "Failed to setup system bind mounts."
fi

# Handle EFI if needed
if is_uefi; then
    info "UEFI System Detected"
    # Try to auto-detect EFI partition from fstab
    load_efi_from_fstab=0
    fstab="$BOOT_ASSIST_TARGET/etc/fstab"
    
    if [[ -f "$fstab" ]]; then
        # Simple grep for /boot/efi
        efi_line=$(grep "/boot/efi" "$fstab" | head -1)
        if [[ -n "$efi_line" ]]; then
             # Try to resolve
             info "Found EFI entry in fstab."
        fi
    fi
    
    # Just ask user or auto-find first vfat partition?
    # efi_repair.sh has select_efi_partition logic
    # We can try to use `mount_manager.sh`'s `mount_efi` failure logic?
    # Or just call select_efi_partition which is exported
    
    selected_efi=$(select_efi_partition)
    if [[ -n "$selected_efi" ]]; then
        mount_efi "$selected_efi"
    else
        warn "No EFI partition mounted. Grub install may fail if it's needed."
    fi
fi

# 3. Perform Repair
section "Repair Options"

echo "1) Reinstall GRUB (Auto-Detect)"
echo "2) Rebuild Initramfs (update-initramfs -u)"
echo "3) Open Shell in Chroot"
echo "4) Cancel"

read -p "Select Operation [1]: " op
op="${op:-1}"

case "$op" in
    1)
        grub_reinstall_auto
        ;;
    2)
         if run_in_chroot update-initramfs -u; then
             success "Initramfs updated"
         else
             error "Failed to update initramfs"
         fi
         ;;
    3)
        enter_chroot
        ;;
    *)
        info "Cancelled."
        ;;
esac

# 4. Cleanup
section "Cleanup"
unmount_target

success "Done. You can reboot now."
read -p "Press Enter to return to menu..."
