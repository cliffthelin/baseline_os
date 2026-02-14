# Baseline OS: Package Inventory

**Scope:** This inventory itemizes every package, tool, and library currently in use by the Baseline OS project. It covers the build system, the installation tools, and the runtime environment (initramfs).

## 1. Core Platform (The "Key Things")

### Kernel
*   **Package Name:** `linux-virt` (Alpine Linux v3.19)
*   **Version:** 6.x (Latest from Alpine netboot release)
*   **Source URL:** `https://dl-cdn.alpinelinux.org/alpine/v3.19/releases/x86_64/netboot/vmlinuz-virt`
*   **Purpose:** Provides the Linux kernel (vmlinuz) optimized for virtual environments and broad hardware compatibility.

### Installer Creation & Distribution Tools
Software used to build or write the Baseline OS image.
*   **Balena Etcher / Rufus / dd:** (External) Recommended tools for writing the generated Image/ISO to physical USB media.
*   **QEMU:** (Build dependency) Used for testing and simulation (`qemu-system-x86_64`).
*   **BusyBox:** (Build dependency & Runtime) Provides the core shell environment and `switch_root` logic.

## 2. Runtime Binaries (In Initramfs)

These are the executable programs "harvested" from the host or downloaded and included in the final system image.

| Binary Name | Source Package (Host/Upstream) | Purpose |
| :--- | :--- | :--- |
| **kmscon** | `kmscon` | **Terminal Emulator.** Replaces kernel VT. Runs the TUI. |
| **python3** | `python3` (Core) | **Runtime Logic.** Executes the Textual UI (`app.py`). |
| **bash** | `bash` | **Shell.** Required for complex repair scripts. |
| **systemd-udevd** | `systemd` / `udev` | **Device Manager.** Manages hotplug/seat events. |
| **udevadm** | `systemd` / `udev` | **Device Control.** Triggers events, settles hardware. |
| **parted** | `parted` | **Disk Partitioning.** Used to resize/repair disks. |
| **lsblk** | `util-linux` | **Disk Listing.** Enumerates block devices. |
| **findmnt** | `util-linux` | **Mount Listing.** Finds mounted filesystems. |
| **blkid** | `util-linux` | **UUID/Label Discovery.** Identifies partition types. |
| **efibootmgr** | `efibootmgr` | **Boot Loader Config.** Manipulates UEFI variables. |
| **wpa_supplicant** | `wpa_supplicant` | **Wi-Fi Connection.** Manages wireless networks. |
| **testdisk** | `testdisk-7.2` (CGSecurity) | **Data Recovery.** Partition table recovery tool. |
| **photorec** | `testdisk-7.2` (CGSecurity) | **File Recovery.** Signature-based file carving. |
| **input_id** | `udev` (helpers) | **Input Classification.** Identifies Mouse vs Keyboard. |

## 3. Libraries (Granular Detail)

### Graphical & Terminal Subsystem (KMSCON Stack)
*   **libtsm:** Terminal State Machine (VT100 emulation).
*   **libdrm:** Direct Rendering Manager (Kernel graphics API).
*   **libgbm:** Generic Buffer Management.
*   **libEGL:** Interface between rendering APIs and windowing system.
*   **libGLESv2:** OpenGL ES 2.0 (Hardware acceleration).
*   **libxkbcommon:** Keyboard layout handling.
*   **libudev:** Hardware device access.
*   **libpango:** Text layout and rendering.
*   **libglib-2.0:** Core application building blocks (C library).
*   **libfreetype:** Font rasterization.
*   **libfontconfig:** Font configuration and discovery.

### Python Environment
*   **textual:** TUI Framework (The main UI library).
*   **rich:** Terminal formatting and rendering backend for Textual.
*   **markdown:** (Implicit via Textual) Markdown rendering support.
*   **pygments:** Syntax highlighting support.
*   **typing_extensions:** Backported type hints.

### System Support libraries
*   **libc.so.6 (glibc):** Standard C Library.
*   **liblzma:** XZ compression support.
*   **libzstd:** Zstandard compression support.
*   **libmount:** Filesystem mounting library.
*   **libblkid:** Block device identification library.
*   **libkmod:** Kernel module loading library.
*   **libcap:** Linux capabilities support.

## 4. Build System Scripts
The custom software that ties it all together (`src/` and `build_system/`).
*   `01_fetch_robust_kernel.sh`: Kernel downloader.
*   `02_build_kmscon_initrd.sh`: Main build orchestrator and harvester.
*   `03_run_sledgehammer.sh`: QEMU simulation runner.
*   `src/baseline.py`: Application entry point.
*   `src/ui/*`: The User Interface implementation.
