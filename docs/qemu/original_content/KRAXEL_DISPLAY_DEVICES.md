# VGA and other display devices in qemu
*Source: [Gerd Hoffmann (Kraxel) Blog](https://www.kraxel.org/blog/2019/09/display-devices-in-qemu/)*

There are alot of emulated display devices available in qemu. This blog post introduces them, explains the differences between them and the use cases they are good for.

## standard VGA
- qemu: `-vga std` or `-device VGA`
- ✓ VGA compatible
- ✓ vgabios support
- ✓ UEFI support (QemuVideoDxe)
- ✓ linux driver (bochs-drm.ko)

This is the default display device (on x86). It provides full VGA compatibility and support for a simple linear framebuffer (using the bochs dispi interface). It is the best choice compatibility wise. The device has 16 MB of video memory by default (`vgamem_mb=16`).

## bochs display device
- qemu: `-device bochs-display`
- ✗ not VGA compatible
- ✓ vgabios support
- ✓ UEFI support (QemuVideoDxe)
- ✓ linux driver (bochs-drm.ko)

This device supports a simple linear framebuffer. It also uses the bochs dispi interface for modesetting, therefore the linear framebuffer configuration is fully compatible to the standard VGA device.
The bochs display is not VGA compatible though. There is no support for text mode, planar video modes, memory windows at 0xa0000 and other legacy VGA features in the virtual hardware.
Main advantage over standard VGA is that this device is alot simpler.

## virtio vga
- qemu: `-vga virtio` or `-device virtio-vga`
- ✓ VGA compatible
- ✓ linux driver (virtio-gpu.ko)

This is a modern, virtio-based display device designed for virtual machines. It comes with VGA compatibility mode. You need a guest driver to make full use of this device.

## virtio gpu
- qemu: `-device virtio-gpu-pci`
- ✗ not VGA compatible
- ✗ no vgabios support
- ✓ UEFI support (VirtioGpuDxe)
- ✓ linux driver (virtio-gpu.ko)

This device lacks VGA compatibility mode but is otherwise identical to the virtio vga device.

## qxl vga
- qemu: `-vga qxl` or `-device qxl-vga`.
- ✓ VGA compatible
- ✓ linux driver (qxl.ko)
- ✓ windows driver

This is a slightly dated display device designed for virtual machines. It comes with VGA compatibility mode. You need a guest driver to make full use of this device.

## recommendations
For the desktop use case (assuming display performance matters and/or you need multihead support), in order of preference:
- virtio vga or virtio gpu, if your guest has drivers
- qxl vga, if your guest has drivers
- bochs display device, when using UEFI
- standard VGA

For the server use case (assuming the GUI is rarely used, or not at all), in order of preference:
- serial console, if you can work without a GUI
- bochs display device, when using UEFI
- standard VGA
