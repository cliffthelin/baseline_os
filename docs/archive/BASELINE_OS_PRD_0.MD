# BASELINE_OS Product Requirement Document (PRD)

## 1. Overview
BASELINE_OS is a major evolution of the `GRUB_ASSIST` project. While `GRUB_ASSIST` is a recovery toolkit running on an existing OS or Live VS, **BASELINE_OS** aims to be a standalone, minimal, bootable Operating System. It is designed to act as a "Recovery & Administration Companion" that can be installed alongside Windows/Linux or run from a USB drive.

The core user experience will shift from a Bash-based menu system to a **modern, mouse-driven TUI (Text User Interface)** built with **Python and Textual**. This interface will mimic a modern GUI (windows, widgets, mouse support) while remaining lightweight and text-based, ensuring compatibility with a wide range of hardware without requiring a heavy display server like X11 or Wayland.

## 2. Core Value Proposition
- **"Always-Available" Recovery**: A rock-solid fallback OS that is always there when the main OS fails.
- **Modern Experience on Minimal Hardware**: A GUI-like experience using TUI technology, usable on headless servers or broken graphics stacks.
- **AI-Native**: Deep integration with AI (Gemini) to diagnose issues, explain logs, and guide repairs actively.
- **Universal Portability**: Run from internal drive (dedicated partition) or portable USB.

## 3. Key Features

### 3.1. The "Desktop" TUI
- Built using **Python Textual**.
- **Mouse Support**: Full click, drag, and scroll capabilities in the terminal.
- **Window Management**: Multiple tools open essentially as "windows" or tabs.
- **Visuals**: Modern look (CSS-driven styling in terminal), animations, and intuitive layout.
- **Dashboard**: Real-time system stats (CPU, RAM, Disk health), Network status, and AI Assistant presence.

### 3.2. Operating System Foundation
- **Base**: A minimal Linux distribution (e.g., Alpine Linux, stripped-down Debian/Ubuntu, or a custom buildroot).
- **Boot**: Fast boot time, directly into the Python TUI application.
- **Drivers**: Broad hardware support (network, storage controllers, filesystems) to ensure it can see and repair other OSs.

### 3.3. Recovery & Repair (Evolution of GRUB_ASSIST)
- **Boot Repair**: Automated fixes for GRUB, EFI, and Windows Boot Manager.
- **Filesystem Tools**: Gparted-like TUI for partitioning (resize, move, format).
- **Data Recovery**: Integrated TestDisk/PhotoRec with a user-friendly Textual wrapper.
- **Chroot Management**: One-click "Enter Chroot" for detected Linux installations.
- **Password Reset**: Tools for resetting Windows and Linux user passwords.

### 3.4. AI Integration
- **Context-Aware Assistance**: The AI sees the logs and errors currently displayed.
- **Auto-Diagnose**: AI analyzes boot logs and suggests specific repairs.
- **Conversational Interface**: Chat with the AI about the system state directly in a side panel.

### 3.5. Installation & Portability
- **Dual/Multi-Boot Installer**: Smart installer that shrinks existing partitions to install BASELINE_OS safely alongside Windows/Linux.
- **Portable Mode**: "Burn to USB" feature effectively creates a persistent portable OS.
- **Self-Healing**: Ability to reinstall/update itself from the network.

## 4. Technical Architecture

### 4.1. Software Stack
- **Language**: Python 3.10+ (Primary), Bash (Legacy/Low-level wrappers).
- **UI Framework**: [Textual](https://textual.textualize.io/).
- **System Interface**: `psutil`, `pyudev` for hardware monitoring; `subprocess` for invoking system tools (parted, grub-install).
- **AI Backend**: Google Gemini API (via system-installed/user-provided keys).

### 4.2. File System Layout
- **Root**: Read-only compressed root (SquashFS) for stability.
- **Persistence**: OverlayFS for typical user data, logs, and updates.
- **Partitioning**: 
    - EFI Partition (Shared)
    - Boot Partition
    - Main System Partition (Small, ~2-4GB)

## 5. Roadmap

### Phase 1: The Prototype (Current)
- [ ] Create Python environment with Textual.
- [ ] Port key `GRUB_ASSIST` logic (Device discovery, simple repair) to Python functions.
- [ ] Build the main "Dashboard" TUI layout.
- [ ] Implement basic "Auto-Diagnose" in the new interface.

### Phase 2: The OS Build
- [ ] Create build scripts to generate a bootable ISO containing the Python env.
- [ ] Ensure minimal graphical requirement (FrameBuffer console).
- [ ] Implement Networking setup in TUI (WiFi connection).

### Phase 3: Advanced Features & AI
- [ ] Full integration of Recovery Tools (TestDisk wrappers).
- [ ] Deep AI Chat integration.
- [ ] Installer logic (Install to HDD).

## 6. User Success Criteria
- User can boot BASELINE_OS from USB.
- User acts comfortably with Mouse in the TUI.
- User can successfully mount and repair a broken Ubuntu/Windows installation using the new interface.

This project plan outlines the transition of your current "Boot_Assist" set of scripts into "AntiGravity OS"—a standalone, purpose-built, minimal Linux distribution designed for rock-solid recovery operations, independent of complex GPU drivers.

This plan moves away from "hijacking" a heavy Ubuntu Live ISO and toward building a lean, framebuffer-driven environment where a Python TUI is the primary interface.

---

# Project Requirement Document (PRD): AntiGravity OS

## 1. Executive Summary

AntiGravity OS is a specialized, lightweight Linux-based recovery environment. Unlike traditional recovery disks that rely on complex GUI stacks (like X11 or Wayland) which can fail on aging or damaged GPUs, AntiGravity OS uses the Linux kernel's native framebuffer to render a rich, modern Terminal User Interface (TUI). Its primary goal is to boot reliably on almost any x86_64 hardware that can pass POST, providing immediate access to diagnostic, repair, and data recovery tools, augmented by AI assistance.

## 2. Primary Goals & Objectives

1. **Zero GPU Dependency:** Eliminate reliance on proprietary or complex open-source GPU drivers. If the BIOS/UEFI can display text, the OS must boot and display its interface.
2. **Standalone Architecture:** Transition from modifying an existing Ubuntu ISO to a custom-built, minimal initramfs-based OS.
3. **TUI-First UX:** Replace the current mix of Bash menus and NCURSES with a unified, cohesive Python-based TUI (using libraries like Textual or Rich) that feels like a modern GUI (mouse support, layout panels, visual feedback).
4. **Feature Parity & Expansion:** Port all existing Boot_Assist capabilities (GRUB repair, password reset, recovery tools, AI dashboard) into the new Python framework.

## 3. Target Architecture Overhaul

| Component | Current State (Boot_Assist) | Future State (AntiGravity OS) |
| --- | --- | --- |
| **Base OS** | Full Ubuntu Desktop/Server Live environment. | Minimal Linux Kernel + custom Initramfs (RAM Disk). |
| **Display Driver** | Standard Linux DRM/Generic drivers attempting to load GUI. | Linux Framebuffer (fbdev) or simple DRM/KMS. |
| **Interface Logic** | Bash scripts, `dialog/whiptail`, NCURSES. | Python 3 application (e.g., Textual) acting as `init`. |
| **Tool Dependencies** | Relies on `apt` packages installed in the live environment. | Static binaries compiled and included in the initramfs. |
| **Boot Speed** | Slower (loads full OS services like systemd, network managers, GUI). | Extremely Fast (loads only kernel, essential hardware drivers, and the Python app). |

## 4. Phased Implementation Roadmap

### Phase 1: The Foundation (Kernel & Build System)

Establish the build pipeline to create a bootable, minimal Linux image that drops into a Python shell instead of a standard root prompt.

* **Goal:** Boot a machine to a Python prompt over a framebuffer.

### Phase 2: The TUI Framework & Core Porting

Develop the Python TUI scaffolding and port the core system logic from the existing Bash scripts.

* **Goal:** A functional, good-looking TUI menu that can perform basic system reconnaissance (replacing `lsblk` parsing in Bash with Python libraries).

### Phase 3: Tool Integration & Networking

Bring in necessary external binaries (static builds of TestDisk, etc.) and implement networking within the minimal environment.

* **Goal:** The TUI can connect to WiFi and successfully launch external recovery binaries.

### Phase 4: AI, Polish, and Advanced Features

Reconnect the Google Gemini API and finalize advanced features like Windows password resetting.

* **Goal:** Full feature parity with the existing Boot_Assist, running entirely in the new environment.

---

# Feature Checklist & Test Plan

This checklist maps existing features to necessary development tasks for AntiGravity OS.

## ⚙️ Core Infrastructure & TUI (Phases 1 & 2)

| Status | Feature Requirement | Implementation Details | Test Plan |
| --- | --- | --- | --- |
| ☐ | **Build System** | Create scripts to compile a minimal Kernel (5.x+ LTS) and generate the initramfs structure. | Build process completes without error; produces valid kernel and initrd files. |
| ☐ | **Minimal Python Environment** | Compile a stripped-down Python 3 interpreter (no GUI libs, audio, etc.) and essential libraries (requests, rich/textual) for inclusion in initramfs. | Boot image; verify Python starts and can import necessary libraries. |
| ☐ | **Framebuffer TUI Base** | Create the main Python application skeleton using a TUI library. It should handle layout (header, sidebar, main content area) similar to the envisioned design. | Boot on hardware with disabled/broken dedicated GPU. TUI should render correctly with mouse support. |
| ☐ | **Hardware Reconnaissance (Port)** | Port logic from `diagnostics.sh` and `boot_tracker.sh` to Python. Use `pyudev` or parse `/sys/class` directly to list drives, partitions, and existing OS installations. | TUI main screen accurately lists attached NVMe, SATA, and USB drives. |

## 🛠️ Repair & Recovery Modules (Phase 3)

*Note: These require compiling static binaries of existing tools to be placed inside the initramfs.*

| Status | Feature Requirement | Implementation Details | Test Plan |
| --- | --- | --- | --- |
| ☐ | **Partition/File Recovery** | Include static builds of `testdisk`, `photorec`, and `gparted` (terminal version). Python TUI acts as a launcher for these tools. | Launch TestDisk from the TUI; verify it can scan a drive. |
| ☐ | **Drive Imaging (ddrescue)** | Include `ddrescue` static binary. Create a Python TUI form to select Source Drive and Destination Drive, then wrap the `ddrescue` command execution with a progress bar. | Perform a small test image of a USB stick to another USB stick; verify image integrity. |
| ☐ | **Filesystem Repair** | Include static `fsck` tools (e2fsck, ntfsfix, btrfs check). Python script auto-detects FS type and runs appropriate tool. | Corrupt a test ext4 partition slightly; verify the tool detects and fixes it. |
| ☐ | **Windows Password Reset** | Include static `chntpw` binary. Port the existing interactive script logic into a Python wizard step. | On a test Windows installation, successfully blank a user password via the TUI. |
| ☐ | **Advanced Storage (LVM/RAID/LUKS)** | Include static binaries for `mdadm`, `lvm`, and `cryptsetup`. Python must handle unlocking LUKS volumes to make them accessible for repair. | Create a LUKS encrypted volume; verify the TUI prompts for a password and successfully unlocks/mounts it. |

## 🌐 Networking & AI (Phase 4)

| Status | Feature Requirement | Implementation Details | Test Plan |
| --- | --- | --- | --- |
| ☐ | **Networking Stack** | Include minimal network tools in initramfs: DHCP client (e.g., `udhcpc`), Wi-Fi backend (`wpa_supplicant` and firmware). | Boot system; Ethernet should auto-connect. |
| ☐ | **Wi-Fi Configuration TUI** | Port existing Wi-Fi setup logic into a Python TUI form to scan SSIDs and accept passwords. | Successfully connect to a WPA2 Wi-Fi network via the TUI. |
| ☐ | **Configuration Management** | Port the loading of `user.conf` and encrypted `secrets.conf.gpg` to Python. Need GPG functionality in the minimal environment. | Verify API keys and Wi-Fi passwords load automatically on boot. |
| ☐ | **Google Gemini Integration** | Port the AI Assistant logic to use Python's `requests` library. Implement a chat interface within the TUI. | Ask the AI "My computer says GRUB rescue prompt"; verify a relevant response is displayed. |

## 🔧 Boot Repair (The Complex Part - Phase 4)

*Note: This is the hardest part to port from Bash because it involves chrooting into the broken system.*

| Status | Feature Requirement | Implementation Details | Test Plan |
| --- | --- | --- | --- |
| ☐ | **Mount Management** | Port `mount_manager.sh` to Python. Need robust logic to identify root, EFI, and separate `/boot` partitions and mount them in the correct order into a temporary directory. | Successfully mount a complex Linux installation (with separate /boot/efi). |
| ☐ | **Chroot Execution Wrapper** | Develop a Python function that uses `os.chroot` or `subprocess` to execute commands *inside* the mounted broken system environment. | Verify a simple command like `chroot /mnt/target ls /` returns the target's files, not the live environment's. |
| ☐ | **GRUB/EFI Repair Logic** | Port `grub_repair.sh` and `efi_repair.sh` logic. This involves calling the *target system's* `grub-install` and `update-grub` binaries inside the chroot. | Corrupt GRUB on a test VM; run the "Auto-Diagnose & Repair"; verify the VM boots correctly afterward. |