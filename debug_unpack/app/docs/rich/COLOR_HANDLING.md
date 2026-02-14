# Rich Documentation & Color Handling

## Original Content Archive
This guide is synthesized from the following original sources included in `official_archive/`:
- **[Rich Documentation](official_archive/RAW_rich_index.html)**: Official ReadTheDocs (Introduction).

## Overview
**Rich** is a Python library for rich text and plotting in the terminal.
- **Supports**: Colors, Styles, Tables, Syntax Highlighting, Progress Bars.
- **Auto-Detection**: It attempts to detect terminal capabilities.

## Force Color (Critical for FbTerm)
Rich sometimes detects dumb terminals incorrectly in minimal environments.
Force color mode:
```python
from rich.console import Console
console = Console(force_terminal=True, color_system="256")
```

## Color Systems
- `auto`: Default detection.
- `standard`: 8 colors.
- `256`: 256 colors.
- `truecolor`: 16.7 million colors.
- `windows`: Legacy Windows console.

## Troubleshooting
If colors are missing in FbTerm:
1. Ensure `TERM` is set to `fbterm` or `xterm-256color`.
2. Force `color_system="256"` in your code.
3. Check `COLORTERM` environment variable.

## Maintenance
To update the RAW mirrors:
```bash
python3 docs/utils/doc_updater.py
```
