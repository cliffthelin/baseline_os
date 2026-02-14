# 🧭 Baseline OS: Strategic Installation Design

This document outlines the "Tiered Hydration" strategy for Baseline OS, enabling a robust "no-internet" core that can be expanded into a full AI-agentic suite once connectivity is established.

---

## 🏗️ The Multi-Tiered Strategy

To ensure Baseline OS can be used in both remote emergency scenarios (no internet) and full forensic workstation modes (high internet), we use a four-tier architecture.

### Tier 1: The Sledgehammer (Offline Core)

* **Format**: Minimal `initrd.img` (Initramfs).
* **Availability**: Offline (Pre-baked into the ISO/Image).
* **Zero-Dependency Design**: Tier 1 ships with **Pre-built Static Binaries** and a **Bundled Python 3.12 Runtime** at `/opt/python`. This ensures the system acts as a pure "Firmware" environment with zero reliance on external operating systems or packages.
* **Core Services**:
  * Python Runtime + Textual TUI (Self-contained).
  * Basic Networking (WiFi/LAN drivers).
  * Hardcoded Static Binaries: `ddrescue`, `testdisk`, `photorec`, `chntpw`.
* **Capability**: This tier allows you to boot, connect to a network, mount/wipe disks, and reset Windows passwords with **zero external downloads**.

### Tier 2: The Foundation (Vault Handoff)

* **Process**: First-boot Setup.
* **Availability**: Offline.
* **Action**: User selects a physical partition to serve as the "Persistence Root".
* **Capability**: Baseline OS prepares the filesystem (BTRFS/ZFS) and initializes the encrypted **Vault**. This creates a permanent, secure home on the drive for Tier 3.

### Tier 3: The Hydration (Online Expansion)

* **Process**: "Hydrate System" button in the AI Hub.
* **Availability**: **Online Required**.
* **Action**: Downloads large, mutable dependencies into the Persistence Vault.
  * **NVM & Node.js**: Required for Gemini, Claude, and Copilot CLIs.
  * **AV Definitions**: ClamAV signature updates.
  * **Forensic Dictionaries**: Wordlists for password recovery.
* **Advantage**: Keeps the base ISO small (~400MB) while allowing the installed system to become a powerful 5GB+ workstation.

### Tier 4: The Snapshot (Stability)

* **Process**: Automatic.
* **Action**: After a successful "Hydration" or major AI CLI update, the system creates a filesystem snapshot (e.g., `btrfs subvolume snapshot`).
* **Capability**: If a new Node.js package or AI update breaks the environment, the user can select "Boot Previous Snapshot" from the startup GRUB menu.

---

## 🔌 Strategic Implementation Roadmap

### 1. The "Hydration" Service

We need to add a `lib/hydration.py` module that:

1. Verifies the Vault is unlocked.
2. Checks for an internet connection.
3. Orchestrates `npm install` and `wget` tasks efficiently.

### 2. Versioned Overlays

Instead of installing directly to the base OS, the hydration service writes to the Vault. We use **OverlayFS** at boot to merge the "Read-Only Core" with the "Mutable Vault" so they appear as one unified system to the user.

### 3. "Firmware-Only" Updates

* **Core Bugfixes**: Distributed as a new `initrd.img` (replace file on drive).
* **App Logic Updates**: Can be pulled via Git into the Vault and overlaid on top of the core `/app` directory.

---

## ✅ Summary of User Benefits

* **Resilience**: The system always works for core tasks, even if the "expansion" layer gets corrupted or blocked by a firewall.

* **Security**: Large AI tools and dependencies are contained within the encrypted vault, not the public boot partition.
* **Agility**: We can update the UI and AI logic daily without needing to re-vamp the entire ISO kernel.
