# QEMU Options
*Source: [Gentoo Wiki](https://wiki.gentoo.org/wiki/QEMU/Options)*

## Display options
There are a few available options for specifying the kind of display to use in QEMU.
- `-display sdl`: Display video output via SDL (usually in a separate graphics window).
- `-display curses`: Displays video output via curses.
- `-display none`: Do not display video output.
- `-display gtk`: Display video output in a GTK window. This is probably the option most users are looking for.
- `-display vnc=127.0.0.1:<X>`: Start a VNC server on display X.

## Graphics cards
QEMU can emulate several graphics cards:
- `-vga cirrus`: Simple graphics card. Every guest OS has a built-in driver.
- `-vga std`: Support resolutions >= 1280x1024x16. Linux, Windows XP and newer guests have a built-in driver.
- `-vga vmware`: VMware SVGA-II, a more powerful graphics card.
- `-vga qxl`: More powerful graphics card for use with SPICE.

### Guest screen resolutions greater than 1920x1024
The default graphics memory for clients is insufficient to be able to run with higher resolutions (eg 4K). In order to overcome this restriction, add the following device option to the command line:

```
qemu-system-x86_64 -device VGA,vgamem_mb=64 ...
```
Once inside the desktop on the client, the higher screen resolutions should be available to select and save.
