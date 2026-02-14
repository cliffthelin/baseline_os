# Source Document and Tagged Context Index

This document serves as a central reference for all components involved in the Baseline OS display and application stack. It indexes technical manuals, source locations, and context tags to aid in troubleshooting and development.

## Display Stack Components and Context

| Component | Role | Context Tags | Docs Available? |
|-----------|------|--------------|-----------------|
| **QEMU** | Hardware Emulator (GPU) | `gpu` `resolution` `driver` `bochs` `virtio` | ✅ `docs/qemu/DISPLAY_CONFIG.md` (Raw Mirrors + Update Tool) |
| **Linux Kernel** | Framebuffer Driver | `fbdev` `fbcon` `vesafb` | ✅ `docs/kernel/FRAMEBUFFER_DOCS.md` (Official Archive + Wiki + Update Tool) |
| **FbTerm** | Framebuffer Terminal | `terminal` `emulator` `256-color` | ✅ `docs/fbterm/FBTERM_TECHNICAL.md` (Source + Wiki + Update Tool) |
| **Terminfo** | Terminal Capability DB | `terminfo` `capabilities` | ✅ `docs/terminfo/CAPABILITIES.md` (Official Archive + Man + Update Tool) |
| **GPM** | Mouse Server | `mouse` `input` `pointer` | ✅ `docs/gpm/MANUAL.md` (Official Archive + Man + Update Tool) |
| **Python** | Runtime Environment | `python` `runtime` | ✅ `docs/python/RESOURCES.md` (Official Archive + Curses + Maintenance) |
| **Rich** | Rendering Engine | `rendering` `ansi` | ✅ `docs/rich/COLOR_HANDLING.md` (ReadTheDocs Archive + Maintenance) |
| **Textual** | TUI Framework | `tui` `widgets` | ✅ `docs/textual/RESOURCES.md` (Official Archive + Tutorial + Maintenance) |
| **DocUpdater** | Maintenance Tool | `sync` `diff` `archive` | ✅ `docs/utils/UPDATER_MANUAL.md` |

---

## Source Index

### 1. QEMU Display (Hardware Layer)
- **Source**: [QEMU Documentation](https://www.qemu.org/docs/master/system/devices/graphics.html)
- **Context**: Defines the virtual hardware capabilities (resolution, color depth).
- **Critical Settings**: `-device bochs-display`, `-display gtk`, `vga=0x...`
- **Features**: 
  - `bochs-display`: Supports high resolution non-standard modes.
  - `std`: Standard VGA (limited).

### 2. Linux Framebuffer (Driver Layer)
- **Source**: `docs/kernel/FRAMEBUFFER_DOCS.md`
- **Context**: The kernel interface to graphics memory. `/dev/fb0`.
- **Modes**:
  - `fbcon`: The text console on framebuffer (Limited to 16 colors).
  - `bit depth`: 8bpp, 16bpp, 24bpp, 32bpp.
- **Troubleshooting**: `fbset -i`, `cat /sys/class/graphics/fb0/bits_per_pixel`

### 3. FbTerm (Terminal Emulator Layer)
- **Source**: `docs/fbterm/FBTERM_TECHNICAL.md`
- **Context**: Userspace terminal emulator that draws directly to framebuffer.
- **Limits**: 
  - Uses **Private Escape Sequences** for 256 colors (`ESC[1;n}`).
  - Does NOT support standard `xterm-256color` sequences `ESC[38;5;n`.
- **Modes**: 256 color mode requires `TERM=fbterm`.

### 4. Terminfo (Capability Layer)
- **Source**: `man 5 terminfo` (Standard functionality)
- **Context**: Database describing how to control the terminal.
- **Critical Tags**: `colors`, `setaf`, `setab`, `initc`.
- **Issue**: Standard `xterm-256color` terminfo uses standard sequences. `fbterm` terminfo uses private sequences.
- **Dependencies**: Requires `ncurses-base` or custom terminfo file in `/usr/share/terminfo`.

### 5. Rich (Rendering Layer)
- **Source**: [Rich Documentation](https://rich.readthedocs.io/)
- **Context**: Generates escape codes. Uses `pygments`.
- **Color Detection**:
  - Checks `TERM` variable.
  - Checks `COLORTERM` variable (if set to `truecolor` or `24bit`, overrides terminfo).
  - Queries `terminfo` (via standard python calls).
- **Issue**: If Rich thinks it's `xterm-256color` (via TERM) but FbTerm is used, it emits incompatible codes. If `TERM=fbterm` and terminfo is present, Rich detects 256 colors and uses `setaf`/`setab` from terminfo.

### 6. Textual (Application Layer)
- **Source**: `TextualDocs/`
- **Context**: High-level TUI framework.
- **Tags**: `app` `css` `theme` `driver`.
- **Config**: `ANSI_COLOR` setting, `driver` setting.
- **Architecture**: Textual wraps Rich Console. It converts CSS colors -> Rich Styles -> Escape Codes.

---

## Action Plan to Troubleshoot 16-Color Issue

1. **Verify FbTerm Capability**: Run standard 256-color test script (Already added to `init`).
2. **Verify Terminfo Loading**: Ensure `TERMINFO` env var points to valid db in initramfs.
3. **Verify Python Detection**: Run `python3 -m rich.diagnose` inside the environment if possible.
