# Linux Kernel Framebuffer Master Guide

## Original Content Archive
This guide is synthesized from the following original sources included in `official_archive/` and `community_archive/`:

### Official Kernel Documentation (Raw HTML)
- **[Index](official_archive/RAW_fb_index.html)**: Main entry point for Frame Buffer documentation.
- **[API Reference](official_archive/RAW_fb_api.html)**: The Frame Buffer Device API.
- **[Framebuffer Device](official_archive/RAW_fb_framebuffer.html)**: General overview of `/dev/fb*`.
- **[Console (fbcon)](official_archive/RAW_fb_fbcon.html)**: The text console subsystem.
- **[VESA Driver](official_archive/RAW_fb_vesafb.html)**: Generic VESA driver documentation.
- **[Mode Database](official_archive/RAW_fb_modedb.html)**: `modedb` and video mode handling.

### Community Documentation (Raw HTML)
- **[ArchWiki: KMS](community_archive/RAW_arch_kms.html)**: Kernel Mode Setting (Modern standard).
- **[ArchWiki: Console](community_archive/RAW_arch_console.html)**: Linux console configuration.
- **[Gentoo Wiki: Framebuffer](community_archive/RAW_gentoo_fbdev.html)**: Gentoo configuration guide.

### Text Originals
- [`ORIGINAL_FRAMEBUFFER_DOCS.txt`](ORIGINAL_FRAMEBUFFER_DOCS.txt): Legacy kernel documentation (text format).

## Overview
The **Linux Framebuffer (`fbdev`)** is a graphic hardware-independent abstraction layer to show graphics on a console without relyin on X Window System or Wayland.
- Device Node: `/dev/fb0`
- Config Tool: `fbset`

## Kernel Configuration
To enable framebuffer support, the following kernel options are typically required:
```
Device Drivers -> Graphics support -> Frame buffer Devices
  <*> Support for frame buffer devices
  <*> VESA VGA graphics support (CONFIG_FB_VESA)
  <*> EFI-based Framebuffer Support (CONFIG_FB_EFI)

Device Drivers -> Graphics support -> Console display driver support
  <*> Framebuffer Console support (CONFIG_FRAMEBUFFER_CONSOLE)
  [*] Map the console to the primary display device
```

## Boot Parameters
Common kernel boot parameters for framebuffer control:
- `vga=ask`: Ask for video mode at boot (Legacy bios).
- `video=vesafb:1024x768-32`: Force specific VESA mode.
- `nomodeset`: Disable Kernel Mode Setting (KMS) and fallback to generic drivers.
- `fbcon=font:TER16x32`: Set console font (if compiled in).

## Troubleshooting
- **No `/dev/fb0`**: Check `dmesg | grep fb`. Ensure drivers (`vesafb`, `efifb`, or GPU specific) are loaded.
- **Wrong Resolution**: Use `fbset -i` to check current mode. Use `fbset <mode>` to change.
- **Garbage Output**: Check color depth (16 vs 32 bit). `fbset -depth 32`.

## Maintenance
To update the RAW mirrors:
```bash
python3 docs/utils/doc_updater.py
```
