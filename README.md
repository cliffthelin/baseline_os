# 🚀 Baseline OS: Super-Resilient Forensic & Recovery TUI

Baseline OS is a high-resiliency, terminal-native operating environment designed for system reconnaissance, disk forensics, and AI-assisted recovery. It operates as a read-only firmware-style system that boots entirely into RAM, ensuring an immutable core while providing secure, encrypted persistence for user data.

---

## 🧭 Multi-Tier Installation Strategy

Baseline OS follows a "Tiered Hydration" model, allowing you to start with a minimal offline core and expand into a full AI workstation as needed.

### Tier 1: Offline Core (The Sledgehammer)

**Start here if**: You need an emergency recovery environment immediately.

* **Method**: Boot from Live USB.
* **Capabilities**: Full access to forensics tools (`ddrescue`, `testdisk`, `chntpw`), network drivers, and basic TUI.
* **Advancement**: To move to Tier 2, follow the **Setup** prompt on first boot to select a persistent drive.

### Tier 2: Vault Foundation (Persistence)

**Start here if**: You have a dedicated drive and want to save your progress/config.

* **Method**: Run **Setup** locally. Select a partition and create an encrypted **Vault**.
* **Capabilities**: Secure, encrypted storage for logs, forensic images, and system settings.
* **Advancement**: Once a Vault is initialized, connect to the internet and click **"💧 Hydrate"** in the **AI Hub** Hub (`ctrl+t`) to move to Tier 3.

### Tier 3: System Hydration (Online Expansion)

**Start here if**: You need the full AI Agentic experience and have internet.

* **Method**: Trigger via the **"💧 Hydrate"** button in the AI Hub.
* **Dependencies**: Requires 2GB+ of space in your persistent Vault.
* **Capabilities**: Installs Node.js, Gemini CLI, Claude Code, Copilot, and latest AntiVirus signatures.
* **Advancement**: The system automatically captures a state snapshot after hydration to move to Tier 4.

### Tier 4: Stability Snapshots (The Safety Net)

**Start here if**: You are performing critical upgrades or experimental AI tasks.

* **Method**: Managed via the **System Management** menu.
* **Method**: Managed via the **System Management** menu.
* **Capabilities**: Rollback to a known-good "Hydrated" state if an update breaks your environment.

---

## 🛠️ Build, Test & Media Creation

### 1. Rapid Development (QEMU - No ISO required)

For fast iteration on the Python TUI or core scripts, use the one-click QEMU tester. This bypasses ISO packaging and boots the kernel/initramfs directly.

```bash
./test_qemu.sh
```

**What this does**:
* Rebuilds the `initrd.img` with your latest code changes.
* Automatically creates virtual HDD and USB drives for testing.
* Launches QEMU with graphical support and virtual devices.

### 2. One-Click ISO Build

To generate a final, bootable image for physical hardware:

```bash
sudo ./make_iso.sh
```

**What this does**:
* Installs `meson`, `ninja`, `xorriso`, and development headers.
* Fetches the Alpine-virt kernel and forensic tools.
* Compiles the core terminal engine and RAM disk.
* Generates the final bootable image at **`dist/baseline_os.iso`**.

### 2. Create Bootable Media (Safe Flash)

We provide a safe, interactive script to flash the ISO to a USB drive. It automatically filters for USB devices and warns you if there are existing files on the drive.

```bash
sudo ./flash_usb.sh
```

**What this does**:

* **Safety Filter**: Only lists devices with USB transport (won't let you wipe your hard drive).
* **Data Audit**: Scans existing partitions and tells you how many files are about to be deleted.
* **Final Confirmation**: Requires a manual `YES` once you see the drive model, size, and file count.

### 3. Final Installation (The Vault)

To install Baseline OS permanently to a hard drive with encryption:

1. Follow the **Setup** menu that appears automatically.
2. Select your target drive/partition and set your **Vault Password**.

---

## 🔐 Security & Personalization (The Vault)

Baseline OS uses a "Pointer" system to manage persistence without cluttering the boot partition.

### The Vault System

* **Location**: Configured via the `need_setup` flow on first boot. Default is `~/.baseline_os_vault`.
* **Encrypted Storage**: Uses AES-256 (OpenSSL) and optionally GPG to secure your AI keys, logs, and config.
* **Live Decryption**: When unlocked, your data is mounted to `/tmp/baseline_vault_live` (RAM), leaving no trace on physical disks when powered down.

### Multi-User / Profiles

* You can create multiple vaults on the same drive.
* At startup, select **"Create New Vault"** to add a new profile.
* To switch, simplemente enter the passphrase for the desired vault.

### Bypassing Persistence

If you need to perform a "Forensic Zero" scan with absolutely no local data loading:

* Select **"Skip (Start Temporary Session)"** at the unlock screen.
* No vault will be mounted, and all changes will be lost on reboot.

---

## 🤖 AI Assistance Hub

Baseline OS integrates four major AI CLI providers for real-time recovery guidance.

| Provider | Purpose | Mode |
| --- | --- | --- |
| **Gemini CLI** | Full system agency & sessions | Agentic/Chat |
| **OpenCode** | Multi-backend open-source tool | Chat |
| **Claude Code** | Advanced multimodal reasoning | Agentic |
| **Copilot CLI** | Codebase & Terminal expert | Agentic |

### API Key Management

* **Application entry**: Go to the **AI Hub** tab and click **"Set API Key"**. It will be saved securely to your encrypted vault.
* **Manual Entry**: Place your keys in `~/.config/baseline_os/gemini_api_key`.
* **Auto-Detection**: The system prioritizes Vault keys, then environment variables, then local config files.

---

## 📋 System Tools & Capabilities

### Core Rescue Tools

* **ddrescue**: Imaging failing drives with retry logic.
* **testdisk / photorec**: Partition recovery and file carving.
* **chntpw**: Resetting Windows local passwords.
* **cryptsetup**: Managing LUKS/BitLocker encrypted volumes.

### Diagnostics

* **BootTracker**: Monitors the startup sequence and identifies hardware/network failures.
* **SmartCtl**: Real-time HDD/SSD health reports.
* **Memtester**: Validation of system memory.

### Terminal & AI Terminal

Baseline OS features a unified **Split-Screen Terminal** (`ctrl+t` or via menu) that pairs a standard bash shell with an AI Hub.

**Built-in AI Buttons:**

* 🆕 **New Session**: Clears chat memory to start a fresh context.
* 📊 **Summarize**: Prompts the AI to analyze current system health and logs.
* 💡 **Suggestions**: Asks the AI for recovery strategies or missing security tests.
* 📋 **Copy**: Quick-copy the last AI response to the system clipboard.
* ⚙️ **Builder**: Helps construct complex forensic prompts.
* 💾 **Export**: Saves the current conversation as a Markdown file in your Vault.

**AI Modes:**

* **Agentic (YOLO)**: The AI can propose and (with approval) execute bash commands to fix your system.
* **Chat**: Standard text-only interaction for advice and explanation.

---

## 🚀 Boot Walkthrough & Troubleshooting

### 1. The Startup Sequence

On boot, the **StartupManager** runs 6 core health checks:

* 🔑 **AI API Key**: Validates your Gemini/Anthropic credentials.
* 🔒 **Vault Security**: Verifies decryption and integrity.
* 🌐 **WiFi/LAN**: Checks for active routing and IP assignment.
* 🚀 **Boot Config**: Validates GRUB and EFI integrity.
* 🛡️ **AntiVirus**: Checks ClamAV engine and signature status.
* 💿 **Disk Health**: Runs SMART checks on all physical drives.

### 2. Resolving Errors with AI

If a startup task fails (Red icon):

1. Navigate to the **Diagnostics** tab.
2. Select the failed task to see the specific error log.
3. Open the **AI Terminal**.
4. The AI is automatically aware of these failures. You can ask: *"How do I fix the 'Disk Health' failure?"* or use the **Summarize** button for a unified recovery plan.

### 3. BootTracker

The **BootTracker** (found in the Diagnostics tab) keeps a persistent log of every boot attempt and failure. Use this to identify intermittent hardware issues or degraded RAID arrays.

---

## 🧹 Maintenance & Unloading

Since extended packages are stored in your encrypted Vault, they do not touch your core system.

### De-hydrating (Removing AI Suites)

To free up space or remove individual AI CLI tools:

1. Open the **AI Terminal Hub** and click **"💧 Hydrate"**.
2. Use the **"Clean Vault"** or **"Uninstall"** buttons (available for hydrated groups).
3. Alternatively, manual removal can be done via the terminal:

    ```bash
    # Remove all Node.js/AI data
    rm -rf ~/.nvm
    ```

### Wiping Persistence

To completely reset Baseline OS to its factory Tier 1 state:

1. Simply delete the `.baseline_os_vault` directory (or your custom vault root).
2. On next boot, the system will prompt for a fresh **Setup**.

---

### 📦 Internal Dependencies (Bundled)

Baseline OS is self-contained. The following are pre-packaged within the `initrd.img` and do not require your host system to have them installed to run the OS (only to build it):

* **Python 3.12 Runtime**: Located at `/opt/python`. Powers the entire TUI and system orchestration logic.
* **Textual & Rich Libraries**: Pre-installed within the bundled Python environment.
* **KMSCON & Libtsm**: The terminal engine that provides the high-performance console.

---

## 💻 Dependencies (Local Development Only)

To run Baseline OS in a local "Development" mode or to build a new ISO:

* **Python 3.12+**
* **Textual / Rich** (`pip install -r src/requirements.txt`)
* **OpenSSL** (System package)
* **xclip** (for clipboard support)
* **NVM / Node** (for AI CLIs like Claude/Copilot)

Run locally using: `./run_local.sh`
