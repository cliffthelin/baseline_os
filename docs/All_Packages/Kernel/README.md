# Kernel Documentation

## Version Info
*   **Distribution:** Alpine Linux v3.19
*   **Flavor:** `virt` (Virtualization optimized)
*   **Kernel Version:** 6.x (Rolling with Alpine release)

## Purpose
The `virt` kernel is optimized for low overhead in virtual machines (like our QEMU environment) and bare metal servers with standard hardware support. Only essential drivers are included to keep the size small (~10MB) for fast booting.

## Source
[Alpine Linux Netboot Release](https://dl-cdn.alpinelinux.org/alpine/v3.19/releases/x86_64/netboot/)
