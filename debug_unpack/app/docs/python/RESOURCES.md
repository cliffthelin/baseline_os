# Python 3.12 Development Resources

## Original Content Archive
This guide is synthesized from the following original sources included in `official_archive/`:
- **[Library Index](official_archive/RAW_py312_index.html)**: Official Python 3.12 Library Reference.
- **[Curses Module](official_archive/RAW_curses_module.html)**: Terminal handling for character-cell displays.
- **[Curses HOWTO](official_archive/RAW_curses_howto.html)**: Official tutorial for using curses with Python.

## Quick Reference
- **Version**: Python 3.12.3
- **Location**: `/usr/bin/python3` (or initramfs path)

## Key Modules for TUI
- `curses`: Low-level terminal control.
- `shutil`: High-level file operations (`shutil.get_terminal_size()`).
- `os`: OS interactions (`os.environ`, `os.system`).
- `subprocess`: Spawning new processes.

## Troubleshooting
### 1. Module Not Found
Ensure `PYTHONPATH` includes your library directory if running from a custom location.

### 2. Curses Issues
- `_curses.error: setupterm: could not find terminfo database`: set `TERMINFO` env var or ensure `/usr/share/terminfo` exists.
- `TERM` environment variable must be set (e.g. `linux`, `xterm-256color`, `fbterm`).

## Maintenance
To update the RAW mirrors:
```bash
python3 docs/utils/doc_updater.py
```
