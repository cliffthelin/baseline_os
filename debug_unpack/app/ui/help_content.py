"""
Documentation Content for Baseline OS Help Screen
"""

HELP_TOPICS = {
    "setup": """
# Setup & Installation

**Prerequisites**
- USB Drive (8GB+)
- x86_64 System (UEFI or Legacy BIOS)

**First Run**
1. **Persistence Setup**: On first launch, you will be prompted to select a storage location. Default: `~/.baseline_os_persistence/`.
2. **Theme**: Go to Settings to choose a theme that suits your environment.
3. **Network**: Use the Connectivity tab to connect to WiFi or Ethernet.

**Persistence**
Your configurations, logs, and custom themes are stored in the selected persistence folder. You can change this location at any time in the **Storage Settings** section of this Help screen.
""",

    "features": """
# Features Overview

**Dashboard**
- Real-time hardware reconnaissance.
- Boot status analysis.
- AI Troubleshooting suggestions.

**Tools**
- **Disk Management**: Partitioning (parted), Formatting, Mounting.
- **Connectivity**: WiFi (wpa_supplicant), Ethernet management.
- **Diagnostics**: SMART checks, hardware stress testing, system logs.
- **Repairs**: GRUB re-installation, EFIBootMgr, Password reset (chntpw).
- **Imaging**: Disk cloning (dd), Data recovery (ddrescue).

**AI Integration**
- Context-aware command assistance.
- Error log analysis.
- Automated repair suggestions.
""",

    "walkthrough": """
# Walkthrough: Recovering a System

1. **Boot**: Launch Baseline OS from USB.
2. **Diagnose**: Check the Dashboard for obvious red flags (SMART failures, Boot failures).
3. **Analyze**: Use the **Diagnostics** tab to run a "Health Check".
4. **Mount**: Go to **Disk Management**, select the OS drive, and click "Mount".
5. **Repair**:
   - If bootloader is broken: Use **Boot Repair** -> **Reinstall GRUB**.
   - If password lost: Use **Security Tools** -> **Reset Password**.
6. **Verify**: Reboot and test the system.

**Using AI Assist**
If you get stuck, open the **AI Chat** tab and type your problem. The AI has access to your logs and can suggest specific commands.
""",

    "packages": """
# Usage & Licensing

**Core Packages**
- **Kernel**: Linux 6.x (Minimal)
- **Userland**: BusyBox / ToyBox
- **Python**: 3.12 (Static Build)
- **UI Framework**: Textual

**Licensing**
Baseline OS is open-source software.
- Core: MIT License
- Third-party tools (grub, parted, etc.) retain their respective licenses (GPL, etc.).

**Version**
v1.0.0 (Alpha)
""",

    "ai_setup": """
# AI Setup

**Google Gemini API**
To enable AI features, you need a valid Google Gemini API Key.

1. **Get Key**: Visit Google AI Studio.
2. **Configure**:
   - Go to **Connectivity & Security** -> **Secure Credentials**.
   - Paste your API Key.
   - Click "Save Key".
   
**Privacy**
Your API key is stored locally in `secrets.enc` (encrypted). It is never sent to our servers, only directly to Google's API during chat requests.
"""
}
