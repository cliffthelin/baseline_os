#!/usr/bin/env bash
# =============================================================================
# Boot_Assist: EFI Repair Module
# Functions for managing EFI boot entries and troubleshooting UEFI
# =============================================================================

set -euo pipefail

# Get script directory and source libraries
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source "${SCRIPT_DIR}/lib/common.sh"
source "${SCRIPT_DIR}/lib/mount_manager.sh"

# =============================================================================
# EFI Detection
# =============================================================================

# Check if current system is UEFI
check_uefi_mode() {
    if [[ -d /sys/firmware/efi ]]; then
        success "System is running in UEFI mode"
        return 0
    else
        info "System is running in BIOS/Legacy mode"
        return 1
    fi
}

# Check Secure Boot status
check_secure_boot() {
    section "Secure Boot Status"
    
    if ! command -v mokutil &>/dev/null; then
        warn "mokutil not installed, cannot check Secure Boot"
        return 1
    fi
    
    local sb_state
    sb_state=$(mokutil --sb-state 2>/dev/null || echo "unknown")
    
    if [[ "$sb_state" == *"enabled"* ]]; then
        info "Secure Boot: ENABLED"
        info "EFI bootloader must be signed (use shimx64.efi)"
    elif [[ "$sb_state" == *"disabled"* ]]; then
        info "Secure Boot: DISABLED"
        info "Unsigned bootloaders can be used"
    else
        warn "Could not determine Secure Boot status"
    fi
}

# =============================================================================
# EFI Boot Entries
# =============================================================================

# List all EFI boot entries
list_efi_boot_entries() {
    section "EFI Boot Entries"
    
    if ! is_uefi; then
        info "Not a UEFI system"
        return 1
    fi
    
    if ! command -v efibootmgr &>/dev/null; then
        error "efibootmgr not installed"
        info "Install with: sudo apt install efibootmgr"
        return 1
    fi
    
    echo ""
    efibootmgr -v 2>/dev/null || efibootmgr 2>/dev/null
    echo ""
}

# Get current boot order
get_boot_order() {
    if ! command -v efibootmgr &>/dev/null; then
        return 1
    fi
    
    efibootmgr 2>/dev/null | grep "BootOrder:" | cut -d: -f2 | tr -d ' '
}

# Find Ubuntu boot entry number
find_ubuntu_entry() {
    if ! command -v efibootmgr &>/dev/null; then
        return 1
    fi
    
    local entry
    entry=$(efibootmgr 2>/dev/null | grep -i "ubuntu" | head -1 | grep -oE "Boot[0-9A-Fa-f]+" | sed 's/Boot//')
    echo "$entry"
}

# =============================================================================
# EFI Entry Management
# =============================================================================

# Create a new Ubuntu EFI boot entry
# Usage: create_ubuntu_efi_entry <efi_disk> <efi_partition_number>
create_ubuntu_efi_entry() {
    local disk="$1"
    local part="$2"
    local label="${3:-Ubuntu}"
    local loader="${4:-\\EFI\\ubuntu\\shimx64.efi}"
    
    section "Create Ubuntu EFI Entry"
    
    if ! command -v efibootmgr &>/dev/null; then
        error "efibootmgr not installed"
        return 1
    fi
    
    info "Creating EFI boot entry:"
    kv "Disk" "$disk"
    kv "Partition" "$part"
    kv "Label" "$label"
    kv "Loader" "$loader"
    echo ""
    
    if ! confirm "Create this boot entry?" "n"; then
        return 0
    fi
    
    if sudo efibootmgr -c -d "$disk" -p "$part" -L "$label" -l "$loader"; then
        success "EFI boot entry created"
        echo ""
        list_efi_boot_entries
        return 0
    else
        error "Failed to create EFI boot entry"
        return 1
    fi
}

# Delete an EFI boot entry
# Usage: delete_efi_entry <boot_number>
delete_efi_entry() {
    local bootnum="$1"
    
    section "Delete EFI Entry"
    
    if ! command -v efibootmgr &>/dev/null; then
        error "efibootmgr not installed"
        return 1
    fi
    
    warn "This will delete boot entry: Boot$bootnum"
    
    if ! confirm "Delete this entry?" "n"; then
        return 0
    fi
    
    if sudo efibootmgr -b "$bootnum" -B; then
        success "Boot entry deleted"
        return 0
    else
        error "Failed to delete boot entry"
        return 1
    fi
}

# Set Ubuntu as first boot option
set_ubuntu_first() {
    section "Set Ubuntu First in Boot Order"
    
    if ! command -v efibootmgr &>/dev/null; then
        error "efibootmgr not installed"
        return 1
    fi
    
    local ubuntu_entry
    ubuntu_entry=$(find_ubuntu_entry)
    
    if [[ -z "$ubuntu_entry" ]]; then
        error "No Ubuntu entry found in EFI boot manager"
        info "Create one first using the 'Create EFI entry' option"
        return 1
    fi
    
    info "Found Ubuntu entry: Boot$ubuntu_entry"
    
    local current_order
    current_order=$(get_boot_order)
    info "Current boot order: $current_order"
    
    # Check if Ubuntu is already first
    if [[ "$current_order" == "$ubuntu_entry"* ]]; then
        success "Ubuntu is already first in boot order"
        return 0
    fi
    
    # Build new order with Ubuntu first
    local new_order="$ubuntu_entry"
    for entry in ${current_order//,/ }; do
        if [[ "$entry" != "$ubuntu_entry" ]]; then
            new_order="$new_order,$entry"
        fi
    done
    
    info "New boot order will be: $new_order"
    
    if ! confirm "Apply this boot order?" "y"; then
        return 0
    fi
    
    if sudo efibootmgr -o "$new_order"; then
        success "Boot order updated"
        list_efi_boot_entries
        return 0
    else
        error "Failed to update boot order"
        return 1
    fi
}

# =============================================================================
# EFI Partition Checks
# =============================================================================

# Check EFI partition contents
check_efi_contents() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    local efi_mount="$target/boot/efi"
    
    section "EFI Partition Contents"
    
    if ! is_mounted "$efi_mount"; then
        warn "EFI partition not mounted at $efi_mount"
        return 1
    fi
    
    echo -e "\n${C_BOLD}EFI directory structure:${C_RESET}"
    find "$efi_mount" -maxdepth 3 -type d 2>/dev/null | head -20
    
    echo -e "\n${C_BOLD}Ubuntu EFI files:${C_RESET}"
    local ubuntu_efi="$efi_mount/EFI/ubuntu"
    
    if [[ -d "$ubuntu_efi" ]]; then
        ls -la "$ubuntu_efi"
        
        # Check for key files
        echo ""
        if [[ -f "$ubuntu_efi/shimx64.efi" ]]; then
            success "shimx64.efi present (Secure Boot compatible)"
        else
            warn "shimx64.efi NOT found"
        fi
        
        if [[ -f "$ubuntu_efi/grubx64.efi" ]]; then
            success "grubx64.efi present"
        else
            warn "grubx64.efi NOT found"
        fi
        
        if [[ -f "$ubuntu_efi/grub.cfg" ]]; then
            info "grub.cfg present in EFI"
        fi
    else
        error "Ubuntu EFI directory not found: $ubuntu_efi"
        info "GRUB may need to be reinstalled for UEFI"
    fi
}

# Verify EFI partition is properly formatted
verify_efi_partition() {
    local efi_dev="$1"
    
    section "Verify EFI Partition"
    
    if [[ ! -b "$efi_dev" ]]; then
        error "Not a block device: $efi_dev"
        return 1
    fi
    
    local fstype
    fstype=$(get_fstype "$efi_dev")
    
    if [[ "$fstype" == "vfat" ]]; then
        success "EFI partition is FAT32 (vfat) - correct"
    else
        error "EFI partition should be FAT32, found: $fstype"
        return 1
    fi
    
    # Check partition type (if gdisk available)
    if command -v gdisk &>/dev/null; then
        local part_type
        part_type=$(sudo gdisk -l "${efi_dev%[0-9]*}" 2>/dev/null | grep "EF00" || true)
        
        if [[ -n "$part_type" ]]; then
            success "Partition has correct EFI System type (EF00)"
        else
            warn "Partition may not be marked as EFI System Partition"
        fi
    fi
}

# =============================================================================
# EFI Recovery
# =============================================================================

# Full EFI recovery wizard
efi_recovery_wizard() {
    header "EFI Recovery Wizard"
    
    if ! is_uefi; then
        info "System is not running in UEFI mode"
        info "EFI recovery is not applicable"
        return 0
    fi
    
    check_secure_boot
    echo ""
    
    step 1 "Checking current EFI entries..."
    list_efi_boot_entries
    
    local ubuntu_entry
    ubuntu_entry=$(find_ubuntu_entry)
    
    if [[ -z "$ubuntu_entry" ]]; then
        step 2 "Ubuntu entry not found - creating one..."
        
        # Need EFI device info
        local efi_dev
        efi_dev=$(load_state "efi_dev")
        
        if [[ -z "$efi_dev" ]]; then
            error "EFI device not known"
            info "Please mount EFI partition first"
            return 1
        fi
        
        # Parse disk and partition
        local disk part
        if [[ "$efi_dev" =~ (/dev/nvme[0-9]+n[0-9]+)p([0-9]+) ]]; then
            disk="${BASH_REMATCH[1]}"
            part="${BASH_REMATCH[2]}"
        elif [[ "$efi_dev" =~ (/dev/[a-z]+)([0-9]+) ]]; then
            disk="${BASH_REMATCH[1]}"
            part="${BASH_REMATCH[2]}"
        fi
        
        create_ubuntu_efi_entry "$disk" "$part"
    else
        info "Ubuntu entry exists: Boot$ubuntu_entry"
    fi
    
    step 3 "Checking boot order..."
    set_ubuntu_first
    
    step 4 "Checking EFI contents..."
    check_efi_contents
    
    success "EFI recovery complete"
}

# =============================================================================
# Interactive Menu
# =============================================================================

efi_menu() {
    while true; do
        echo ""
        echo -e "${C_BOLD}EFI Repair Menu:${C_RESET}"
        echo "  1) Check UEFI mode"
        echo "  2) Check Secure Boot"
        echo "  3) List EFI boot entries"
        echo "  4) Create Ubuntu boot entry"
        echo "  5) Set Ubuntu first in boot order"
        echo "  6) Check EFI partition contents"
        echo "  7) Full EFI recovery wizard"
        echo "  8) Back"
        echo ""
        
        local choice
        choice=$(prompt_input "Select option")
        
        case "$choice" in
            1) check_uefi_mode ;;
            2) check_secure_boot ;;
            3) list_efi_boot_entries ;;
            4) 
                local disk part
                disk=$(prompt_input "EFI disk (e.g., /dev/sda or /dev/nvme0n1)")
                part=$(prompt_input "EFI partition number (e.g., 1)")
                create_ubuntu_efi_entry "$disk" "$part"
                ;;
            5) set_ubuntu_first ;;
            6) check_efi_contents ;;
            7) efi_recovery_wizard ;;
            8|q|b) return 0 ;;
            *) warn "Invalid option" ;;
        esac
        
        pause
    done
}

# Export functions
export -f check_uefi_mode check_secure_boot
export -f list_efi_boot_entries get_boot_order find_ubuntu_entry
export -f create_ubuntu_efi_entry delete_efi_entry set_ubuntu_first
export -f check_efi_contents verify_efi_partition
export -f efi_recovery_wizard efi_menu

# =============================================================================
# Standalone Execution
# =============================================================================

if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    header "EFI Repair Module"
    
    check_sudo
    
    if ! is_uefi; then
        warn "This system is not running in UEFI mode"
        warn "EFI tools may have limited functionality"
    fi
    
    efi_menu
fi
