# Textual Framework Resources

## Original Content Archive
This guide is synthesized from the following original sources included in `official_archive/`:
- **[Home Page](official_archive/RAW_textual_index.html)**: Textual Framework Overview.
- **[Tutorial](official_archive/RAW_textual_tutorial.html)**: Official Tutorial.
- **[Widgets](official_archive/RAW_textual_widgets.html)**: Widget Reference.

## Overview
**Textual** is a TUI framework for Python inspired by modern web development.
- **CSS**: Uses CSS for styling (`.tcss` files).
- **Widgets**: Rich set of built-in components (Header, Footer, Static, Input).
- **Layouts**: Responsive grid and flexbox layouts.

## Key Concepts
- **App**: `App` class is the entry point.
- **Screen**: Manage multiple application screens (`push_screen`).
- **Compose**: `compose()` method builds the widget tree.
- **Mount**: `on_mount()` handles startup logic.

## Resources
- **Source Code**: [github.com/Textualize/textual](https://github.com/Textualize/textual)
- **Discord**: [textualize.io/discord](https://textualize.io/discord)

## Maintenance
To update the RAW mirrors:
```bash
python3 docs/utils/doc_updater.py
```
