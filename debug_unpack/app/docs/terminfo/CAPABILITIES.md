# Terminfo Capabilities Guide

## Original Content Archive
This guide is synthesized from the following original sources included in `official_archive/`:
- **[Terminfo Man Page](official_archive/RAW_terminfo_man.html)**: Official Ncurses manual page for `terminfo(5)`.
- **[Ncurses Home](official_archive/RAW_ncurses_home.html)**: Official Ncurses project page.
- [`ORIGINAL_MAN_PAGE.txt`](ORIGINAL_MAN_PAGE.txt): Full manual page (`man 5 terminfo`).

## Overview
**Terminfo** is a database of terminal capability descriptions. It allows programs like `ncurses`, `fbterm`, and `less` to output correctly to various terminal emulators.

## Key Capabilities (Color)
- `setaf`: Set foreground color (ANSI).
- `setab`: Set background color (ANSI).
- `colors`: Number of colors supported (e.g., 8, 16, 256).
- `pairs`: Number of color pairs supported.

## Troubleshooting 256 Colors
- **Verify**: `infocmp fbterm | grep colors` should show `colors#256`.
- **Compile**: `tic -x foobar.src` compiles a source file to binary database (`~/.terminfo`).
- **Decompile**: `infocmp fbterm > fbterm.src` dumps existing binary to source.

## Maintenance
To update the RAW mirrors:
```bash
python3 docs/utils/doc_updater.py
```
