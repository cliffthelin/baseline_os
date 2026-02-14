# Safe ASCII & Unicode Icons for Baseline OS (TTY/Console)

## Overview
Baseline OS runs in a pure Linux Console environment (TTY). By default, it uses **KMSCON** with **GNU Unifont**.
-   **KMSCON**: A terminal emulator that runs in the kernel graphics layer, allowing better font support than the standard `agetty`.
-   **GNU Unifont**: A font that covers the entire Unicode Basic Multilingual Plane (BMP).

**Good News**: This means you generally **DO NOT** need to stick to strict 7-bit ASCII. You can use standard Unicode symbols.
**Bad News**: You generally **CANNOT** use "Nerd Fonts", color emojis, or Private Use Area (PUA) icons, as `unifont` does not include them.

## Safe Collections
The following categories are supported by Unifont and will render correctly in `kmscon`.

### 1. Block Elements (Resizing / UI)
Reliable for progress bars, borders, and visual weight.
Range: `U+2580` - `U+259F`

| Char | Hex | Name |
| :--- | :--- | :--- |
| █ | 2588 | Full Block |
| ▌ | 258C | Left Half Block |
| ▐ | 2590 | Right Half Block |
| ▄ | 2584 | Lower Half Block |
| ▀ | 2580 | Upper Half Block |
| ▒ | 2592 | Medium Shade |
| ░ | 2591 | Light Shade |

### 2. Geometric Shapes (Status Indicators)
Useful for lists, bullet points, and status LEDs.
Range: `U+25A0` - `U+25FF`

| Char | Hex | Name |
| :--- | :--- | :--- |
| ■ | 25A0 | Black Square |
| □ | 25A1 | White Square |
| ▲ | 25B2 | Black Up-Pointing Triangle |
| ▼ | 25BC | Black Down-Pointing Triangle |
| ▶ | 25B6 | Black Right-Pointing Triangle |
| ● | 25CF | Black Circle |
| ○ | 25CB | White Circle |
| ◊ | 25CA | Lozenge |

### 3. Common Symbols (UI Feedback)
Standard feedback icons supported by Unifont.

| Char | Hex | Meaning |
| :--- | :--- | :--- |
| ✔ | 2714 | Check (Heavy) |
| ✘ | 2718 | Cross (Heavy) |
| ⚠ | 26A0 | Warning Sign |
| ℹ | 2139 | Information |
| ★ | 2605 | Star (Filled) |
| ⚙ | 2699 | Gear (Settings) *May appear small/crude* |
| 🔒 | 1F512 | Lock *Verify support (high unicode)* |
| 🔐 | 1F510 | Closed Lock with Key |

*> Note: High-bit unicode like Emojis (🔒) might render as monochrome simple glyphs or rectangular boxes depending on the exact unifont version installed.*

### 4. Box Drawing (Layouts)
Used heavily by `textual` for TUI borders.
Range: `U+2500` - `U+257F`

## Unsafe Categories (Do Not Use)
-   **Nerd Fonts / Powerline**: Symbols in the `E0A0-E0D6` range (, , ). These require patched fonts (like "Hack Nerd Font") which are likely not available in the raw KMSCON session.
-   **Color Emojis**: The TTY does not support color bitmaps. They will render as black/white outlines at best.

## References
For a complete queryable list, consult these resources:
-   **[Unicode 13.0 Charts](https://unicode.org/charts/)**: Look for "Geometric Shapes", "Dingbats", and "Block Elements".
-   **[Figures (npm)](https://github.com/sindresorhus/figures)**: A popular library listing "safe" fallback symbols for terminals.
