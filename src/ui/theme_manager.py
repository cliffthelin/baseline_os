import json
import os
import glob
from pathlib import Path
from ui.theme_presets import THEME_PRESETS

# Theme Config stored in consolidated persistence dir
def get_theme_dir():
    """Get theme directory with robust fallback for live ISO environments."""
    try:
        from lib.persistence import get_vault_root
        vault_root = get_vault_root()
        theme_dir = vault_root / "config" / "baseline_os" / "themes"
        # Verify the path is sane (no weird characters, absolute path)
        theme_dir_str = str(theme_dir)
        if theme_dir.is_absolute() and '"' not in theme_dir_str and "'" not in theme_dir_str:
            theme_dir.mkdir(parents=True, exist_ok=True)
            # Test write access
            test_file = theme_dir / ".test"
            test_file.touch()
            test_file.unlink()
            return theme_dir
    except Exception:
        pass
    
    # Fallback to /tmp for live ISO or when vault is inaccessible
    fallback = Path("/tmp/baseline_os_themes")
    fallback.mkdir(parents=True, exist_ok=True)
    return fallback

def get_dynamic_tcss_path():
    tdir = get_theme_dir()
    return str(tdir / "dynamic_theme.tcss")

def get_last_session_file():
    """Get last session file with fallback."""
    try:
        from lib.persistence import get_vault_root
        vault_root = get_vault_root()
        session_file = vault_root / "config" / "baseline_os" / "last_session_theme.json"
        session_dir = session_file.parent
        session_dir.mkdir(parents=True, exist_ok=True)
        return str(session_file)
    except Exception:
        pass
    return str(Path("/tmp/baseline_os_themes/last_session_theme.json"))

# Standard Xterm 256 Color Palette (Approximation)
ANSI_COLORS = [
    "#000000", "#800000", "#008000", "#808000", "#000080", "#800080", "#008080", "#c0c0c0",
    "#808080", "#ff0000", "#00ff00", "#ffff00", "#0000ff", "#ff00ff", "#00ffff", "#ffffff",
    "#000000", "#00005f", "#000087", "#0000af", "#0000d7", "#0000ff", "#005f00", "#005f5f",
    "#005f87", "#005faf", "#005fd7", "#005fff", "#008700", "#00875f", "#008787", "#0087af",
    "#0087d7", "#0087ff", "#00af00", "#00af5f", "#00af87", "#00afaf", "#00afd7", "#00afff",
    "#00d700", "#00d75f", "#00d787", "#00d7af", "#00d7d7", "#00d7ff", "#00ff00", "#00ff5f",
    "#00ff87", "#00ffaf", "#00ffd7", "#00ffff", "#5f0000", "#5f005f", "#5f0087", "#5f00af",
    "#5f00d7", "#5f00ff", "#5f5f00", "#5f5f5f", "#5f5f87", "#5f5faf", "#5f5fd7", "#5f5fff",
    "#5f8700", "#5f875f", "#5f8787", "#5f87af", "#5f87d7", "#5f87ff", "#5faf00", "#5faf5f",
    "#5faf87", "#5fafaf", "#5fafd7", "#5fafff", "#5fd700", "#5fd75f", "#5fd787", "#5fd7af",
    "#5fd7d7", "#5fd7ff", "#5fff00", "#5fff5f", "#5fff87", "#5fffaf", "#5fffd7", "#5fffff",
    "#870000", "#87005f", "#870087", "#8700af", "#8700d7", "#8700ff", "#875f00", "#875f5f",
    "#875f87", "#875faf", "#875fd7", "#875fff", "#878700", "#87875f", "#878787", "#8787af",
    "#8787d7", "#8787ff", "#87af00", "#87af5f", "#87af87", "#87afaf", "#87afd7", "#87afff",
    "#87d700", "#87d75f", "#87d787", "#87d7af", "#87d7d7", "#87d7ff", "#87ff00", "#87ff5f",
    "#87ff87", "#87ffaf", "#87ffd7", "#87ffff", "#af0000", "#af005f", "#af0087", "#af00af",
    "#af00d7", "#af00ff", "#af5f00", "#af5f5f", "#af5f87", "#af5faf", "#af5fd7", "#af5fff",
    "#af8700", "#af875f", "#af8787", "#af87af", "#af87d7", "#af87ff", "#afaf00", "#afaf5f",
    "#afaf87", "#afafaf", "#afafd7", "#afafff", "#afd700", "#afd75f", "#afd787", "#afd7af",
    "#afd7d7", "#afd7ff", "#afff00", "#afff5f", "#afff87", "#afffaf", "#afffd7", "#afffff",
    "#d70000", "#d7005f", "#d70087", "#d700af", "#d700d7", "#d700ff", "#d75f00", "#d75f5f",
    "#d75f87", "#d75faf", "#d75fd7", "#d75fff", "#d78700", "#d7875f", "#d78787", "#d787af",
    "#d787d7", "#d787ff", "#d7af00", "#d7af5f", "#d7af87", "#d7afaf", "#d7afd7", "#d7afff",
    "#d7d700", "#d7d75f", "#d7d787", "#d7d7af", "#d7d7d7", "#d7d7ff", "#d7ff00", "#d7ff5f",
    "#d7ff87", "#d7ffaf", "#d7ffd7", "#d7ffff", "#ff0000", "#ff005f", "#ff0087", "#ff00af",
    "#ff00d7", "#ff00ff", "#ff5f00", "#ff5f5f", "#ff5f87", "#ff5faf", "#ff5fd7", "#ff5fff",
    "#ff8700", "#ff875f", "#ff8787", "#ff87af", "#ff87d7", "#ff87ff", "#ffaf00", "#ffaf5f",
    "#ffaf87", "#ffafaf", "#ffafd7", "#ffafff", "#ffd700", "#ffd75f", "#ffd787", "#ffd7af",
    "#ffd7d7", "#ffd7ff", "#ffff00", "#ffff5f", "#ffff87", "#ffffaf", "#ffffd7", "#ffffff",
    "#080808", "#121212", "#1c1c1c", "#262626", "#303030", "#3a3a3a", "#444444", "#4e4e4e",
    "#585858", "#626262", "#6c6c6c", "#767676", "#808080", "#8a8a8a", "#949494", "#9e9e9e",
    "#a8a8a8", "#b2b2b2", "#bcbcbc", "#c6c6c6", "#d0d0d0", "#dadada", "#e4e4e4", "#eeeeee"
]

# Ensure we have 256
while len(ANSI_COLORS) < 256:
    ANSI_COLORS.append("#000000")

VARIABLES = [
    "primary",
    "primary-background",
    "secondary",
    "accent",
    "background",
    "foreground",
    "surface",
    "surface-light",
    "success",
    "warning",
    "error",
    "text-muted"
]

DEFAULT_THEME = THEME_PRESETS["tokyo_night"]

SAFE_THEME = {
    "name": "Safe Graphics (High Contrast)",
    "colors": {
        "primary": "blue",
        "primary-background": "black",
        "secondary": "white",
        "accent": "yellow",
        "background": "black",
        "foreground": "white",
        "surface": "black",
        "surface-light": "white",
        "success": "green",
        "warning": "yellow",
        "error": "red",
        "text-muted": "white"
    }
}

class ThemeManager:
    def __init__(self):
        self.safe_mode = os.environ.get("BASELINE_SAFE_GRAPHICS") == "1"
        
        if self.safe_mode:
            self.current_theme = SAFE_THEME.copy()
            self.custom_themes = {}
            # Skip loading custom themes or last session
        else:
            self.current_theme = DEFAULT_THEME.copy()
            self.custom_themes = {}
            
            # Ensure directories exist
            try:
                os.makedirs(get_theme_dir(), exist_ok=True)
            except:
                pass
                
            self.load_custom_themes()
            self.load_last_session()
            # DEBUG: Verify theme loading
            # print(f"DEBUG: Theme Loaded: {self.current_theme.get('name')}")
        
        # Ensure the dynamic file exists on startup
        self.generate_tcss()

    def reload_from_vault(self):
        """Re-scan vault for themes and restore session."""
        if self.safe_mode: return
        
        # Clear existing custom themes to avoid stale entries
        self.custom_themes = {}
        
        # Reload from (now unlocked) vault
        try:
             # Ensure directories exist (might have failed before unlock)
             os.makedirs(get_theme_dir(), exist_ok=True)
        except:
             pass
             
        self.load_custom_themes()
        self.load_last_session()
        self.generate_tcss()

    def load_custom_themes(self):
        """Load all JSON files from the theme directory"""
        if self.safe_mode: return
        try:
            pattern = os.path.join(get_theme_dir(), "*.json")
            for filename in glob.glob(pattern):
                # Skip last session file if it ended up here (though it's in parent dir now)
                if filename == get_last_session_file():
                    continue
                    
                try:
                    with open(filename, "r") as f:
                        data = json.load(f)
                        # Basic validation
                        if "name" in data and "colors" in data:
                            # Use filename stem or name as key? Use name to be friendly.
                            # But we need a unique ID.
                            # Let's use a sanitized version of the name or just the filename stem.
                            file_id = os.path.splitext(os.path.basename(filename))[0]
                            self.custom_themes[file_id] = data
                except:
                    pass
        except Exception as e:
            pass

    def load_last_session(self):
        """Load the last active theme configuration"""
        last_file = get_last_session_file()
        if os.path.exists(last_file):
             try:
                 with open(last_file, "r") as f:
                     self.current_theme = json.load(f)
             except:
                 pass

    def save_theme(self, name: str, colors: dict):
        """Save a custom theme to persistent storage"""
        # Create a safe filename
        safe_name = "".join([c for c in name if c.isalnum() or c in (' ', '-', '_')]).strip().replace(' ', '_').lower()
        if not safe_name:
            safe_name = "unnamed_theme"
            
        filename = os.path.join(get_theme_dir(), f"{safe_name}.json")
        
        theme_data = {
            "name": name,
            "colors": colors
        }
        
        with open(filename, "w") as f:
            json.dump(theme_data, f, indent=4)
        
        # Reload custom themes to include this one
        self.load_custom_themes()
        
        # Set as current and persist session
        self.current_theme = theme_data
        self.persist_session()
        self.generate_tcss()

    def persist_session(self):
        """Save current active theme as the session default"""
        try:
            with open(get_last_session_file(), "w") as f:
                json.dump(self.current_theme, f)
        except:
            pass

    def generate_tcss(self):
        """Generate the textual stylesheet"""
        lines = [f"/* Generated Theme: {self.current_theme.get('name', 'Custom')} */"]
        for var, color in self.current_theme["colors"].items():
            lines.append(f"${var}: {color};")
        
        with open(get_dynamic_tcss_path(), "w") as f:
            f.write("\n".join(lines))

    def get_all_themes(self):
        """Return merged dictionary of Presets and Custom themes"""
        # Start with Presets
        all_themes = THEME_PRESETS.copy()
        # Overlay custom themes (they might overwrite presets if naming collision, which is maybe desired?)
        # To avoid ID collision, custom themes usually have different IDs
        all_themes.update(self.custom_themes)
        return all_themes

    def get_color(self, var_name):
        return self.current_theme["colors"].get(var_name, "#000000")

    def get_variables(self):
        return VARIABLES
    
    def get_ansi_hex(self, index):
        if 0 <= index < 256:
            return ANSI_COLORS[index]
        return "#000000"
    
    def get_closest_ansi_index(self, hex_color):
        """Find the closest ANSI color by RGB Euclidean distance"""
        # Try exact match first
        try:
            return ANSI_COLORS.index(hex_color.lower())
        except ValueError:
            pass
        
        # Parse target color
        try:
            hex_color = hex_color.lstrip('#')
            if len(hex_color) != 6:
                return 0
            r = int(hex_color[0:2], 16)
            g = int(hex_color[2:4], 16)
            b = int(hex_color[4:6], 16)
        except:
            return 0
        
        # Find closest by RGB distance
        best_idx = 0
        best_dist = float('inf')
        
        for i, ansi_hex in enumerate(ANSI_COLORS):
            try:
                ah = ansi_hex.lstrip('#')
                ar = int(ah[0:2], 16)
                ag = int(ah[2:4], 16)
                ab = int(ah[4:6], 16)
                dist = (r - ar)**2 + (g - ag)**2 + (b - ab)**2
                if dist < best_dist:
                    best_dist = dist
                    best_idx = i
            except:
                continue
        
        return best_idx
