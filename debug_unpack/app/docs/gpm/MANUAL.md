# GPM Manual \u0026 Reference

## Original Content Archive
This guide is synthesized from the following original sources included in `official_archive/`:
- **[GitHub README](official_archive/RAW_github_readme.md)**: Official documentation from the source repository.
- [`ORIGINAL_MAN_PAGE.txt`](ORIGINAL_MAN_PAGE.txt): Full manual page (`man gpm`).

## Overview
GPM (General Purpose Mouse) provides mouse support for the text-mode Linux console.
- **Daemon**: `gpm`
- **Config**: `/etc/gpm.conf` or `/etc/conf.d/gpm`

## Usage
Start the daemon:
```bash
gpm -m /dev/input/mice -t imps2
```

## Options
- `-m <device>`: Mouse device (e.g. `/dev/input/mice`, `/dev/psaux`).
- `-t <type>`: Mouse type (e.g. `ps2`, `imps2`, `exps2`).
- `-R`: Repeater mode (useful for QEMU/VMware).

## Troubleshooting
### 1. Mouse not moving
- Check device: `cat /dev/input/mice` and move mouse.
- Try different protocols: `ps2` (standard), `imps2` (wheel), `exps2` (explorer).

### 2. Conflict with X11
- GPM can conflict with X server if not configured correctly.
- Use `-R raw` to repeat raw data to Xorg.

## Maintenance
To update the RAW mirrors:
```bash
python3 docs/utils/doc_updater.py
```
