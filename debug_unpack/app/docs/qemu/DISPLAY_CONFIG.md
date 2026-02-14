# QEMU Display Configuration Master Guide

## original_content
This guide is synthesized from the following original sources included in `original_content/` and `official_archive/`:
- **[Official QEMU System Index](official_archive/OFFICIAL_SYSTEM_INDEX.md)**: The complete system emulation manual structure.
- **[Official Display Invocation](official_archive/OFFICIAL_INVOCATION_DISPLAY.md)**: The authoritative command-line reference for `-display` and `-vga`.
- **[Official VirtIO Devices](official_archive/OFFICIAL_VIRTIO_DEVICES.md)**: Comprehensive VirtIO specification.
- **RAW Web Mirrors**:
  - [`official_archive/RAW_invocation.html`](official_archive/RAW_invocation.html): Exact HTML mirror of the invocation guide.
  - [`official_archive/RAW_virtio_gpu.html`](official_archive/RAW_virtio_gpu.html): Exact HTML mirror of GPU specs.
- [`original_content/KRAXEL_DISPLAY_DEVICES.md`](original_content/KRAXEL_DISPLAY_DEVICES.md): In-depth analysis by Gerd Hoffmann.
- [`original_content/GENTOO_QEMU_OPTIONS.md`](original_content/GENTOO_QEMU_OPTIONS.md): Comprehensive reference for QEMU command-line options.
- [`ORIGINAL_MAN_PAGE.txt`](ORIGINAL_MAN_PAGE.txt): Full manual page for `qemu-system-x86_64`.

### Maintenance
To update the RAW mirrors from their source URLs and see a diff of changes:
```bash
python3 docs/utils/doc_updater.py
```
This ensures your local documentation stays in sync with the upstream source.

## Display Backend
The `-display` option controls how QEMU shows usage output.
- `-display gtk`: Opens a GTK window (Good for testing, high performance).
- `-display curses`: Uses Ncurses in terminal (Limited, no graphics, good for headless).
- `-display none`: Headless.
- `-display sdl`: Uses SDL library (alternative to GTK).

## Graphics Card Device
The `-device` option selects the emulated GPU. Choosing the right one is critical for resolution and compatibility.

### 1. Standard VGA (`-vga std` / `-device VGA`)
- **Compatibility**: High (BIOS/UEFI/Legacy OS).
- **Driver**: `bochs-drm` (Linux), generic VESA.
- **Memory**: Default 16MB. Increase for 4K: `-device VGA,vgamem_mb=64`.
- **Use Case**: General purpose, legacy guests.

### 2. Bochs Display (`-device bochs-display`)
- **Compatibility**: Low (No legacy VGA/Text mode). Requires UEFI or specific kernel driver.
- **Driver**: `bochs-drm`.
- **Security**: Reduced attack surface (simpler code).
- **Use Case**: Modern UEFI guests, Servers.

### 3. Virtio GPU (`-device virtio-vga` / `-device virtio-gpu-pci`)
- **Compatibility**: Requires Guest Drivers. `virtio-vga` has VGA fallback, `virtio-gpu` does not.
- **Performance**: High (paravirtualized). Support for 3D acceleration (`virgl`).
- **Use Case**: Modern Linux Desktops.

### 4. QXL (`-device qxl-vga` / `-device qxl`)
- **Compatibility**: Good (with drivers).
- **Use Case**: SPICE VDI environments, Windows guests (mostly legacy now).

## Troubleshooting

### 1. Black Screen on Boot
- **Cause**: Kernel lacking framebuffer driver or incorrect `vga` parameter.
- **Fix**: 
  - Try `-device VGA` instead of `bochs-display`.
  - Check kernel config for `CONFIG_DRM_BOCHS` or `CONFIG_FB_VESA`.
  - Add `nomodeset` to kernel command line to force generic VESA.

### 2. Stuck at 640x480
- **Cause**: Missing EDID or driver limitations.
- **Fix**:
  - Increase video memory: `-device VGA,vgamem_mb=32`.
  - Check `cat /sys/class/graphics/fb0/virtual_size`.

### 3. Color Depth Issues (Banding)
- **Check**: `cat /sys/class/graphics/fb0/bits_per_pixel`.
- **Fix**: Ensure `bochs-drm` is loaded. `fbcon` might default to 8-bit if using `vesafb` incorrectly.

## Technical Specifications
- **Std VGA Resolution**: Up to 1920x1080 (standard), 4K with extra memory.
- **Bochs Display Resolution**: Arbitrary (limited by guest driver/memory).
- **Bochs Interface**: PCI ID `1234:1111`.

## Tags
`qemu` `vga` `bochs` `virtio` `gpu` `resolution` `driver` `troubleshooting` `memory`
