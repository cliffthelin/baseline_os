# KMSCON Library Audit Report

**Date:** 2026-01-31
**Scope:** Audit of all libraries required, representing, and wired for the KMSCON implementation in Baseline OS.

## 1. Core Architecture
KMSCON uses a modular architecture where the main binary handles the terminal state machine (`libtsm`) and hardware interaction (DRM/KMS), while rendering and font handling are offloaded to dynamically loaded modules.

### Core Binary: `/usr/libexec/kmscon/kmscon`
| Library | Wired in Initramfs? | Purpose | Status |
| :--- | :---: | :--- | :--- |
| **libkmscon-core** | N/A | Main logic (statically linked or part of binary) | ✅ **Active** |
| **libtsm** | ✅ Yes | **Terminal State Machine**. strict VT100/VT102/VT220 emulation. | ✅ **Active** |
| **libudev** | ✅ Yes | **Device Discovery**. Finds keyboards, mice, and GPUs. | ✅ **Active** |
| **libdrm** | ✅ Yes | **Direct Rendering Manager**. Low-level kernel video interface. | ✅ **Active** |
| **libgbm** | ✅ Yes | **Generic Buffer Management**. Memory buffers for graphics. | ✅ **Active** |
| **libEGL** | ✅ Yes | **GL Interface**. Initialization of graphics context. | ✅ **Active** |
| **libGLESv2** | ✅ Yes | **OpenGL ES 2.0**. Hardware accelerated rendering. | ✅ **Active** |
| **libxkbcommon** | ✅ Yes | **Keyboard Handling**. Layouts, keymaps (replaces X11 headers). | ✅ **Active** |
| **libsystemd** | ✅ Yes | **Seat Management**. Integration with `logind` (seat0). | ✅ **Active** |

## 2. Rendering Modules (Plugins)
Located in `/usr/lib/x86_64-linux-gnu/kmscon/`. These are loaded at runtime based on the `--font-engine` or renderer selection.

| Module | Wired in Initramfs? | Dependencies (Recursive) | Purpose |
| :--- | :---: | :--- | :--- |
| **mod-unifont.so** | ✅ Yes | `libc.so.6` | **Default Bitmap Font.** Fast, zero config, safe fallback. |
| **mod-pango.so** | ✅ Yes | `libpango`, `fontconfig`, `freetype`, `glib`, `harfbuzz` | **TrueType/OpenType Rendering.** High quality text, CJK support. |
| **mod-gltex.so** | ✅ Yes | `libGLESv2` | **GL Texture Renderer.** Uses 3D hardware for glyph cache. |
| **mod-pixman.so** | ✅ Yes | `libpixman-1` | **Software Fallback Renderer.** Used if HW acceleration fails. |
| **mod-bbulk.so** | ✅ Yes | `libc` | **Bulk Input?** (Internal helper). |

## 3. Input Subsystem Audit
A critical finding during debugging was the absence of a direct `libinput` link. KMSCON uses raw `evdev` access, but relies heavily on **Udev Properties** to filter devices.

| Component | Wired? | Status | Impact |
| :--- | :---: | :--- | :--- |
| **libinput** | ❌ No | Not linked by default KMSCON build. | KMSCON uses internal evdev handler. |
| **udev helpers** | ✅ **FIXED** | `input_id`, `path_id`, `libinput-device-group` | **Critical.** Without these, devices lack `ID_INPUT` tags and are ignored. |
| **input_id** | ✅ **FIXED** | Binary helper. | Classifies devices (Mouse vs Keyboard). |

## 4. Integration Verification
*   **Fonts:** `mod-pango` is wired and working (confirmed by User font selection test). dejavu-sans-mono was harvested.
*   **Graphics:** DRM/KMS stack is correctly harvested via recursive `ldd` on the core binary.
*   **Input:** Originally broken (Mouse). Fixed by harvesting `/lib/udev/*` helpers which allow `libudev` to properly present devices to KMSCON.

## 5. Wiring Logic (Build System)
The `02_build_kmscon_initrd.sh` script performs the wiring:
1.  **Binary:** Copies `/usr/libexec/kmscon/kmscon`.
2.  **Recursive Libs:** Runs `ldd` on binary AND all plugins to capture dependency tree.
3.  **Modules:** Recursively copies `/usr/lib/x86_64-linux-gnu/kmscon/`.
4.  **Udev:** Copies `udevd`, `udevadm`, rules, AND (as of latest patch) all `/lib/udev/` helpers.

## Conclusion
The KMSCON implementation is fully audited and "wired". The library coverage is complete for both the default (Unifont/FB) and enhanced (Pango/DRM) modes.
