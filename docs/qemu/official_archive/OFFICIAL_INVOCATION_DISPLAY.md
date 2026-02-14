# QEMU Invocation: Display Options
*Source: [Official QEMU Documentation](https://qemu-project.gitlab.io/qemu/system/invocation.html)*

This document details the command line options for controlling QEMU's display output.

## Display Backend (`-display`)
Select type of display to use. Use `-display help` to list the available display types.

- **`sdl`**: Display video output via SDL (usually in a separate graphics window).
  - `gl=on|off|core|es`: Use OpenGL for displaying.
  - `show-cursor=on|off`: Force showing the mouse cursor.
  - `window-close=on|off`: Allow to quit qemu with window close button.

- **`gtk`**: Display video output in a GTK window. This interface provides drop-down menus and other UI elements.
  - `full-screen=on|off`: Start in fullscreen mode.
  - `gl=on|off`: Use OpenGL for displaying.
  - `grab-on-hover=on|off`: Grab keyboard input on mouse hover.
  - `show-menubar=on|off`: Display the main window menubar, defaults to “on”.

- **`curses`**: Display video output via curses. For graphics device models which support a text mode, QEMU can display this output using a curses/ncurses interface.
  - Generally only the VGA device models support text mode.
  - `charset=<encoding>`: Specify font charset (default CP437).

- **`vnc=<display>`**: Start a VNC server on display `<display>` (5900+N).

- **`none`**: Do not display video output.

- **`spice-app`**: Start QEMU as a Spice server and launch the default Spice client application.

## Graphics Card (`-vga`)
Select type of VGA card to emulate.

- **`std`**: Standard VGA card with Bochs VBE extensions. Recommended for guests supporting VESA 2.0 VBE (e.g. Windows XP, Linux). Supports >= 1280x1024x16. Default since QEMU 2.2.
- **`cirrus`**: Cirrus Logic GD5446. Legacy, 16-bit color recommended.
- **`vmware`**: VMWare SVGA-II compatible adapter.
- **`qxl`**: QXL paravirtual graphic card. Recommended for SPICE.
- **`virtio`**: Virtio VGA card.
- **`none`**: Disable VGA card.

## Fullscreen (`-full-screen`)
Start in full screen.

## VNC Server (`-vnc`)
Listen on VNC display and redirect VGA output over VNC session.
- Usage: `-vnc :0` (Listen on 5900).
- `to=L`: Try next available displays until L.
- `password`: Require password authentication.
