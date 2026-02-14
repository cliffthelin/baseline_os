# FbTerm Technical Guide

## Original Content Archive
This guide is synthesized from the following original sources included in `community_archive/`:

### Community Documentation (Raw HTML/MD)
- **[GitHub README](community_archive/RAW_github_readme.md)**: Official README from source repository.
- **[ArchWiki: FbTerm](community_archive/RAW_arch_fbterm.html)**: Comprehensive configuration and troubleshooting.

### Manuals
- [`ORIGINAL_MAN_PAGE.txt`](ORIGINAL_MAN_PAGE.txt): Full manual page (`man fbterm`).

## Overview
**FbTerm (FrameBuffer Terminal)** is a fast terminal emulator for linux with frame buffer device. It provides:
- Fast rendering (GPU accelerated text).
- Internationalization (UTF-8, CJK).
- Modern font support (Fontconfig/Freetype).
- 256 Color Support.
- Private escape sequences.

## Configuration
Configuration file: `~/.fbtermrc` or `/etc/fbterm/fbtermrc`.

### Font Configuration
```ini
font-names=Mono
font-size=16
```

### Color Configuration
FbTerm supports 256 colors, but requires correct `TERM` environment settings.
- **Issue**: Standard `linux` terminfo only supports 8/16 colors.
- **Fix**: Run `export TERM=fbterm` inside FbTerm.
- **Advanced**: compile `terminfo` for `fbterm-256color` if needed.

## Troubleshooting

### 1. 256 Colors Not Working
- **Symptom**: `256_colors.pl` shows only 8/16 colors or blinking text.
- **Cause**: Incorrect `TERM` variable or missing terminfo database entry.
- **Solution**:
  1. Ensure `TERM=fbterm` is set.
  2. Verify `infocmp fbterm` outputs valid data.
  3. Launch via `fbterm -- tmux` to leverage tmux's color handling.

### 2. Keyboard Input Issues
- **Symptom**: Keys not mapping correctly.
- **Solution**: Check `input-method` in `.fbtermrc`. Use `fbterm -v` to see input module details.

### 3. Permission Denied (`/dev/fb0`)
- **Fix**: Add user to `video` group: `usermod -aG video $USER`.

## Maintenance
To update the RAW mirrors:
```bash
python3 docs/utils/doc_updater.py
```
