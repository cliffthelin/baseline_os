#!/usr/bin/env bash
# =============================================================================
# Boot_Assist: GRUB Repair Module
# Functions for reinstalling and updating GRUB bootloader
# =============================================================================

set -euo pipefail

# Get script directory and source libraries
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
source "${SCRIPT_DIR}/lib/common.sh"
source "${SCRIPT_DIR}/lib/mount_manager.sh"

# =============================================================================
# GRUB Detection
# =============================================================================

# Detect installed GRUB packages and type
detect_grub_type() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    
    # Check for GRUB packages in target
    local grub_efi=0
    local grub_pc=0
    
    if [[ -d "$target/usr/lib/grub/x86_64-efi" ]]; then
        grub_efi=1
    fi
    
    if [[ -d "$target/usr/lib/grub/i386-pc" ]]; then
        grub_pc=1
    fi
    
    if [[ $grub_efi -eq 1 && $grub_pc -eq 1 ]]; then
        echo "both"
    elif [[ $grub_efi -eq 1 ]]; then
        echo "efi"
    elif [[ $grub_pc -eq 1 ]]; then
        echo "bios"
    else
        echo "unknown"
    fi
}

# Get the boot disk for BIOS GRUB installation
get_boot_disk() {
    local target_dev="$1"
    local disk=""
    
    # NVMe drives: /dev/nvme0n1p2 -> /dev/nvme0n1
    if [[ "$target_dev" =~ (/dev/nvme[0-9]+n[0-9]+) ]]; then
        disk="${BASH_REMATCH[1]}"
    # SATA/IDE: /dev/sda2 -> /dev/sda
    elif [[ "$target_dev" =~ (/dev/[a-z]+) ]]; then
        disk="${BASH_REMATCH[1]}"
    # MMC: /dev/mmcblk0p2 -> /dev/mmcblk0
    elif [[ "$target_dev" =~ (/dev/mmcblk[0-9]+) ]]; then
        disk="${BASH_REMATCH[1]}"
    fi
    
    echo "$disk"
}

# =============================================================================
# GRUB Installation
# =============================================================================

# Reinstall GRUB for UEFI systems
# Usage: grub_install_uefi [target_mount]
grub_install_uefi() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    
    section "GRUB Install (UEFI)"
    
    # Verify chroot is ready
    if ! is_chroot_ready; then
        error "Chroot environment not ready"
        return 1
    fi
    
    # Check EFI mount
    if ! is_mounted "$target/boot/efi"; then
        error "EFI partition not mounted at $target/boot/efi"
        info "Mount EFI partition first"
        return 1
    fi
    
    info "Installing GRUB for UEFI..."
    
    # Show what we'll do
    echo ""
    echo -e "Commands to run in chroot:"
    echo -e "  ${C_CYAN}grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=ubuntu${C_RESET}"
    echo -e "  ${C_CYAN}update-grub${C_RESET}"
    echo ""
    
    if ! confirm "Proceed with GRUB UEFI installation?" "n"; then
        return 0
    fi
    
    # Run grub-install
    if run_in_chroot grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=ubuntu; then
        success "GRUB installed to EFI"
    else
        error "grub-install failed"
        return 1
    fi
    
    # Run update-grub
    if run_in_chroot update-grub; then
        success "GRUB configuration updated"
    else
        warn "update-grub had issues (check output above)"
    fi
    
    success "GRUB UEFI installation complete"
    return 0
}

# Reinstall GRUB for BIOS/Legacy systems
# Usage: grub_install_bios <disk_device> [target_mount]
grub_install_bios() {
    local disk="$1"
    local target="${2:-$BOOT_ASSIST_TARGET}"
    
    section "GRUB Install (BIOS)"
    
    # Verify chroot is ready
    if ! is_chroot_ready; then
        error "Chroot environment not ready"
        return 1
    fi
    
    # Validate disk
    if [[ ! -b "$disk" ]]; then
        error "Not a block device: $disk"
        return 1
    fi
    
    info "Installing GRUB for BIOS/Legacy boot..."
    
    echo ""
    echo -e "Commands to run in chroot:"
    echo -e "  ${C_CYAN}grub-install $disk${C_RESET}"
    echo -e "  ${C_CYAN}update-grub${C_RESET}"
    echo ""
    
    if ! confirm "Install GRUB to MBR of $disk?" "n"; then
        return 0
    fi
    
    # Run grub-install
    if run_in_chroot grub-install "$disk"; then
        success "GRUB installed to $disk"
    else
        error "grub-install failed"
        return 1
    fi
    
    # Run update-grub
    if run_in_chroot update-grub; then
        success "GRUB configuration updated"
    else
        warn "update-grub had issues"
    fi
    
    success "GRUB BIOS installation complete"
    return 0
}

# Auto-detect and install GRUB
# Usage: grub_reinstall_auto [target_mount]
grub_reinstall_auto() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    
    header "GRUB Auto-Reinstall"
    
    local grub_type
    grub_type=$(detect_grub_type "$target")
    
    info "Detected GRUB type: $grub_type"
    
    case "$grub_type" in
        efi)
            grub_install_uefi "$target"
            ;;
        bios)
            local target_dev
            target_dev=$(load_state "target_dev")
            local disk
            disk=$(get_boot_disk "$target_dev")
            
            if [[ -z "$disk" ]]; then
                disk=$(prompt_input "Enter boot disk (e.g., /dev/sda)")
            fi
            
            grub_install_bios "$disk" "$target"
            ;;
        both)
            info "Both UEFI and BIOS GRUB installed"
            
            if is_uefi; then
                info "Current system is UEFI, using UEFI install"
                grub_install_uefi "$target"
            else
                info "Current system is BIOS, using BIOS install"
                local target_dev
                target_dev=$(load_state "target_dev")
                local disk
                disk=$(get_boot_disk "$target_dev")
                grub_install_bios "$disk" "$target"
            fi
            ;;
        *)
            error "Could not detect GRUB type"
            info "GRUB packages may not be installed on target"
            return 1
            ;;
    esac
}

# =============================================================================
# GRUB Configuration
# =============================================================================

# Update GRUB configuration only (no reinstall)
# Usage: grub_update_config [target_mount]
grub_update_config() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    
    section "Update GRUB Configuration"
    
    if ! is_chroot_ready; then
        error "Chroot environment not ready"
        return 1
    fi
    
    info "This will regenerate /boot/grub/grub.cfg"
    
    if ! confirm "Run update-grub?" "y"; then
        return 0
    fi
    
    if run_in_chroot update-grub; then
        success "GRUB configuration updated"
        return 0
    else
        error "update-grub failed"
        return 1
    fi
}

# View current GRUB configuration
# Usage: grub_view_config [target_mount]
grub_view_config() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    local grub_cfg="$target/boot/grub/grub.cfg"
    
    if [[ ! -f "$grub_cfg" ]]; then
        error "grub.cfg not found at $grub_cfg"
        return 1
    fi
    
    section "GRUB Menu Entries"
    
    # Extract menuentry lines
    grep -E "^\s*menuentry\s+" "$grub_cfg" | while read -r line; do
        # Extract the title
        local title
        title=$(echo "$line" | sed "s/.*menuentry '\([^']*\)'.*/\1/" | sed "s/.*menuentry \"\([^\"]*\)\".*/\1/")
        echo "  • $title"
    done
    
    echo ""
    info "Full config at: $grub_cfg"
}

# View GRUB defaults
# Usage: grub_view_defaults [target_mount]
grub_view_defaults() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    local defaults="$target/etc/default/grub"
    
    if [[ ! -f "$defaults" ]]; then
        warn "/etc/default/grub not found"
        return 1
    fi
    
    section "GRUB Defaults (/etc/default/grub)"
    grep -v "^#" "$defaults" | grep -v "^$"
}

# =============================================================================
# GRUB Repair Helpers
# =============================================================================

# Check if GRUB packages are installed
check_grub_packages() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    
    info "Checking GRUB packages..."
    
    # List GRUB-related packages
    if run_in_chroot dpkg -l 'grub*' 2>/dev/null | grep -E "^ii"; then
        return 0
    else
        warn "Could not list GRUB packages"
        return 1
    fi
}

# Reinstall GRUB packages (if corrupted)
reinstall_grub_packages() {
    local target="${1:-$BOOT_ASSIST_TARGET}"
    
    section "Reinstall GRUB Packages"
    
    if ! is_chroot_ready; then
        error "Chroot environment not ready"
        return 1
    fi
    
    local grub_type
    grub_type=$(detect_grub_type "$target")
    
    local pkg=""
    case "$grub_type" in
        efi)
            pkg="grub-efi-amd64"
            ;;
        bios)
            pkg="grub-pc"
            ;;
        both)
            if is_uefi; then
                pkg="grub-efi-amd64"
            else
                pkg="grub-pc"
            fi
            ;;
        *)
            pkg=$(prompt_input "Enter GRUB package name (grub-efi-amd64 or grub-pc)")
            ;;
    esac
    
    info "Will reinstall: $pkg"
    
    if ! confirm "Reinstall $pkg?" "n"; then
        return 0
    fi
    
    if run_in_chroot apt-get install --reinstall -y "$pkg"; then
        success "GRUB package reinstalled"
    else
        error "Failed to reinstall GRUB package"
        return 1
    fi
}

# Export functions for use
export -f detect_grub_type get_boot_disk
export -f grub_install_uefi grub_install_bios grub_reinstall_auto
export -f grub_update_config grub_view_config grub_view_defaults
export -f check_grub_packages reinstall_grub_packages

# =============================================================================
# Standalone Execution
# =============================================================================

if [[ "${BASH_SOURCE[0]}" == "${0}" ]]; then
    # Running as standalone script
    header "GRUB Repair Module"
    
    check_sudo
    
    if ! is_chroot_ready; then
        error "Chroot environment not ready"
        info "Run boot_assist.sh first to prepare the target"
        exit 1
    fi
    
    grub_reinstall_auto
fi
