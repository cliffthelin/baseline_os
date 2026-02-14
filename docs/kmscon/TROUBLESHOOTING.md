# KMSCON Troubleshooting Guide

## Common Issues

### 1. "KMSCON starts but ignores keyboard input"
**Cause:** `systemd-logind` or udev has not assigned the input devices to the seat KMSCON is running on.
**Solution:**
KMSCON only opens devices associated with its seat. In a standard system, `logind` handles this. In minimal environments (like our initramfs), you must force udev tagging.

Create `/etc/udev/rules.d/99-force-seat.rules`:
```udev
SUBSYSTEM=="input", TAG+="seat", ENV{ID_SEAT}="seat0"
```
Then trigger udev: `udevadm trigger --action=add`.

### 2. "Root cannot log in"
**Cause:** `pam_securetty` check failing.
**Solution:**
Remove or comment out `pam_securetty.so` lines in `/etc/pam.d/login`. KMSCON VTs might not be in `/etc/securetty`.

### 3. "Window Manager / Xorg fails to start from KMSCON"
**Cause:** KMSCON is a DRM master. Xorg also wants to be DRM Master.
**Solution:**
You must switch away from KMSCON or exit it before starting another display server on the same card. They cannot easily coexist on the same VT in the same way legacy `getty` handles it.

### 4. "Fonts look corrupted or missing glyphs (Pango)"
**Cause:** Missing `fontconfig` cache or configuration.
**Solution:**
Ensure `/etc/fonts` exists and populated.
Ensure `/var/cache/fontconfig` exists and is writable.
Ensure actual `.ttf` files are at `/usr/share/fonts/...`.

### 5. "Audio keys not working"
**Cause:** User permissions.
**Solution:** Add user to `audio` group.

### 6. "Terminal not clearing / Colors weird"
**Cause:** Incorrect `TERM` variable.
**Solution:**
KMSCON advertises itself as `xterm-256color` usually, but make sure the `terminfo` database is present (`/usr/share/terminfo`).
Start with `export TERM=xterm-256color`.

### 7. "Mouse cursor missing or stuck"
**Cause:** `libtsm` handling / Input association.
**Solution:**
Ensure `TERM=xterm-256color` (required for mouse reporting protocols to be respected by apps like Textual).
Ensure the mouse input device is actually tagged `seat0`.

## Debugging
To debug, run KMSCON with:
```bash
kmscon --debug --verbose
```
Watch the output for "DRM" errors or "Input" device discovery messages.
