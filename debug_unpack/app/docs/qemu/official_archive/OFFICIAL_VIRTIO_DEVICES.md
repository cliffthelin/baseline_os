# QEMU VirtIO Devices
*Source: [Official QEMU Documentation](https://qemu-project.gitlab.io/qemu/system/devices/virtio/index.html)*

VirtIO devices are paravirtualized devices designed to be efficient to emulate and virtualize. Unless you are specifically trying to exercise a driver for some particular hardware they are the recommended device models to use for virtual machines.

## Overview
- **Standard**: The [VirtIO specification](https://docs.oasis-open.org/virtio/virtio/v1.3/virtio-v1.3.html) is an open standard managed by OASIS.
- **Drivers**: Multiple Operating Systems support drivers for VirtIO with Linux perhaps having the widest range of device types supported.
- **Implementation**: The device implementation can either be provided wholly by QEMU, or in concert with the kernel (known as vhost). The device implementation can also be off-loaded to an external process via [vhost user](https://qemu-project.gitlab.io/qemu/system/devices/virtio/vhost-user.html#vhost-user).

## Device Types
- [VirtIO GPU](https://qemu-project.gitlab.io/qemu/system/devices/virtio/virtio-gpu.html)
- [VirtIO Persistent Memory](https://qemu-project.gitlab.io/qemu/system/devices/virtio/virtio-pmem.html)
- [VirtIO Sound](https://qemu-project.gitlab.io/qemu/system/devices/virtio/virtio-snd.html)
- [vhost-user back ends](https://qemu-project.gitlab.io/qemu/system/devices/virtio/vhost-user.html)
