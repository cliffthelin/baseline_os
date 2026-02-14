# KMSCON: Kernel Mode Setting Console

**KMSCON** is a modern system console for Linux that runs in userspace. It replaces the traditional in-kernel `vt` (virtual terminal) system with a rich, hardware-accelerated terminal emulator that leverages the modern Linux graphics stack (KMS/DRM).

## Purpose
The primary goal of KMSCON is to move the system console out of the kernel. This allows for:
*   **Rich Internationalization:** Full Unicode support (inc. CJK), which the kernel console struggles with.
*   **Modern Graphics:** Uses `libdrm` for hardware-accelerated rendering and `pango` for advanced font handling.
*   **Multi-seat Support:** Can run independent consoles on different physical seats (e.g., multiseat setups).
*   **Userspace flexibility:** Easier to update, configure, and extend without kernel patches.

## History & Status
*   **Origin:** Created around 2012 by David Herrmann (dvdhrm) as a Freedesktop.org project.
*   **Hiatus:** Development stalled around March 2015 as the original author moved on to other systemd/kernel work.
*   **Resurgence:** In 2025, the project saw renewed interest (fork adoption) to support modern initramfs and rescue environments (like Baseline OS).

## Key Components
*   **libtsm:** Implementing the terminal state machine (DEC VT100/VT102/VT220-510 compliance).
*   **libdvdhrm:** Helper library for DRM/KMS interactions (internal).
*   **KMS/DRM:** Direct Rendering Manager backend.
*   **systemd-logind:** Strong integration for seat management (though can run standalone with `--seat` arguments).

## Baseline OS Integration
In Baseline OS, KMSCON is the primary interface for our Rescue/Recovery environment. We use a static build with `unifont` (bitmap) and `pango` (TrueType) backends to ensure a high-quality CLI experience even when the main OS is broken.
