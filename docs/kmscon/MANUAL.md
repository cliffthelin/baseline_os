# KMSCON Manual & Configuration Guide

## Synopsis
```bash
kmscon [OPTIONS...] [ -- /path/to/login/shell ]
```

## Command Line Arguments

### General
*   `--help`: Print usage.
*   `--verbose`: Enable verbose output.
*   `--debug`: Enable full debug logging (critical for troubleshooting).
*   `--silent`: Suppress all output.
*   `--configdir <path>`: Override config location (Default: `/etc/kmscon`).

### Seat & Terminal
*   `--seat <seatname>`: Force KMSCON to run on a specific seat (e.g., `seat0`). This is crucial for environments without `systemd-logind`.
*   `--vt <ttyX>`: Force usage of a specific VT (e.g., `tty1`).
*   `--switchvt`: Automatically switch to the allocated VT on startup (Default: on).
*   `--login`: Launch login process. To run a custom shell/script, usage is `--login -- /path/to/script`.

### Graphics & Fonts
*   `--drm`: Use DRM/KMS backend (Default).
*   `--fbdev`: Use Framebuffer backend (Legacy).
*   `--hwaccel`: Enable 3D hardware acceleration (requires valid Mesa/GPU stack).
*   `--font-engine <engine>`:
    *   `unifont`: Built-in bitmap font (Safe fallback, fast).
    *   `pango`: Uses System fonts (Requires `fontconfig` and `.ttf` files).
*   `--font-size <points>`: Set font size (Default: 12).
*   `--font-name <name>`: Font name for Pango engine (e.g., "DejaVu Sans Mono").

### Input
*   `--xkb-layout <lang>`: Set keyboard layout (e.g., `de`, `us`, `fr`).
*   `--xkb-model <model>`: Set keyboard model (default: `pc105`).
*   `--xkb-repeat-delay`: Key repeat delay.
*   `--xkb-repeat-rate`: Key repeat rate.

## Configuration File
Default path: `/etc/kmscon/kmscon.conf`.
Format is INI-style. Command line args override these values.

```ini
[kmscon]
font-name=DejaVu Sans Mono
font-size=14
xkb-layout=us
```

## Runtime Shortcuts
When running KMSCON, the following shortcuts are available:

*   `Ctrl` + `+`: Increase font size.
*   `Ctrl` + `-`: Decrease font size.
*   `Shift` + `PageUp`: Scroll up history buffer.
*   `Shift` + `PageDown`: Scroll down history buffer.

## Baseline OS Defaults
In the Baseline OS initramfs, we override defaults via `/tmp/kmscon.args` which feeds into the init loop.
Defaults:
*   Engine: `unifont` (or `pango` if user selects)
*   Seat: `seat0` (Forced via udev rules)
*   Shell: `/bin/launch_session.sh` (Wraps the Python TUI)
