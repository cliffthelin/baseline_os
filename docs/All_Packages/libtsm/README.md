# libtsm Documentation

**Status:** Upstream fetch failed (404). Summary synthesized from research.

## Overview
`libtsm` is a state machine designed for DEC VT100-VT520 compatible terminal emulators. It aims to support common standards while maintaining compatibility with existing emulators like xterm, gnome-terminal, and konsole. It acts as a plain state machine without external dependencies, meaning it does not provide rendering or window management functionalities itself.

## Purpose
*   Processes terminal escape sequences for emulation.
*   Acts as the backend logic for `kmscon`.

## Project Home
[https://github.com/kmscon/libtsm](https://github.com/kmscon/libtsm)

## License
MIT-like / LGPL-2.1.
