# QEMU VirtIO GPU Details
*Source: [Official QEMU Documentation](https://qemu-project.gitlab.io/qemu/system/devices/virtio/virtio-gpu.html)*

## Linux Kernel Support
`virtio-gpu` requires a guest Linux kernel built with the `CONFIG_DRM_VIRTIO_GPU` option.

## Variants
QEMU virtio-gpu device variants come in the following form:
- `virtio-vga`: VGA compatible (PCI).
- `virtio-gpu`: Non-VGA (PCI or MMIO).
- `vhost-user-vga`: External process (VGA).
- `vhost-user-pci`: External process (Non-VGA).

## Backends
### 2D Backend
The default 2D backend only performs 2D operations. The guest needs to employ a software renderer (Mesa LLVMpipe) for 3D graphics.
```
-device virtio-gpu
```

### Virglrenderer (3D)
When using virgl accelerated graphics mode, OpenGL API calls are translated into an intermediate representation and sent to the host `virglrenderer` library.
```
-device virtio-gpu-gl
```

### Rutabaga (Vulkan/Wayland)
Can leverage `rutabaga_gfx` for `gfxstream` rendering and Wayland display passthrough.
```
-device virtio-gpu-rutabaga
```
Requires `hostmem` (256M to 8G) and specific capsets (`gfxstream-vulkan`, `cross-domain`).
