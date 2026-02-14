import os

class Icons:
    """
    Centralized icon management.
    Switches between Unicode Emojis and Safe ASCII based on environment variable.
    """
    _safe_mode = os.environ.get("BASELINE_SAFE_GRAPHICS") == "1"

    # Application / Status
    BOOT = "🚀" if not _safe_mode else "[B]"
    HELP = "❓" if not _safe_mode else "[?]"
    DASHBOARD = "📊" if not _safe_mode else "[D]"
    FILES = "📁" if not _safe_mode else "[F]"
    NETWORK = "🌐" if not _safe_mode else "[N]"
    DISKS = "💾" if not _safe_mode else "[S]"
    USB = "🔌" if not _safe_mode else "[U]"
    CD = "💿" if not _safe_mode else "[O]"
    FORENSICS = "🔍" if not _safe_mode else "[I]"
    DIAGNOSTICS = "🩺" if not _safe_mode else "[+]"
    IMAGING = "💿" if not _safe_mode else "[O]"
    DISPLAY = "🖥️" if not _safe_mode else "[V]"
    TERMINAL = "💻" if not _safe_mode else "[_]"
    
    # Rich UI Elements (Restoring User Favorites)
    AI_BOT = "🤖" if not _safe_mode else "[AI]"
    SPY = "🕵️" if not _safe_mode else "[?]"
    BOOT_DISK = "💽" if not _safe_mode else "[D]"
    ROCKET = "🚀" if not _safe_mode else "[^]"
    CHIP = "🔲" if not _safe_mode else "[C]"
    GPU = "🎮" if not _safe_mode else "[G]"
    RAM = "🧠" if not _safe_mode else "[M]"
    THERMOMETER = "🌡️" if not _safe_mode else "[T]"
    SEARCH = "🔍" if not _safe_mode else "[S]"
    TRASH = "🗑️" if not _safe_mode else "[D]"
    BROOM = "🧹" if not _safe_mode else "[C]"
    REPORT = "📋" if not _safe_mode else "[R]"
    
    # Startup / Status Indicators
    KEY = "🔑" if not _safe_mode else "[K]"
    LOCK = "🔒" if not _safe_mode else "[L]"
    WIFI = "🌐" if not _safe_mode else "[W]"
    LAN = "🔌" if not _safe_mode else "[E]"
    BT = "📶" if not _safe_mode else "[B]"
    SHIELD = "🛡️" if not _safe_mode else "[S]"
    
    # Actions
    PLAY = "▶" if not _safe_mode else ">"
    STOP = "⏹" if not _safe_mode else "X"
    REFRESH = "🔄" if not _safe_mode else "R"
    EDIT = "✏️" if not _safe_mode else "E"
    DELETE = "🗑️" if not _safe_mode else "D"
    SAVE = "💾" if not _safe_mode else "S"
    
    # Status Symbols
    SUCCESS = "✅" if not _safe_mode else "OK"
    FAILURE = "❌" if not _safe_mode else "!!"
    WARNING = "⚠️" if not _safe_mode else "!"
    INFO = "ℹ️" if not _safe_mode else "i"
    RUNNING = "⚡" if not _safe_mode else "~"
    QUEUED = "⏳" if not _safe_mode else "."
    
    # Arrows
    ARROW_RIGHT = "→" if not _safe_mode else "->"
    ARROW_LEFT = "←" if not _safe_mode else "<-"
    CHEVRON_RIGHT = "›" if not _safe_mode else ">"
    
    # OS Icons
    OS_WIN = "❖" if not _safe_mode else "[W]"
    OS_LINUX = "🐧" if not _safe_mode else "[L]"
