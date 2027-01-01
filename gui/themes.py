"""
Theme system for light/dark mode.

Colors are still driven explicitly per widget (see gui/widgets.py) so the custom
green/teal accents are preserved. We additionally sync CustomTkinter's global
appearance mode so its built-in chrome (option menus, scrollbars) matches.
"""

import customtkinter as ctk

# Palette: "Terminal Refined" (Direction A) — GitHub-dark neutrals with a
# restrained phosphor green, and a matched GitHub-light variant.
THEMES = {
    "dark": {
        "bg": "#0d1117",
        "fg": "#e6edf3",
        "bg_secondary": "#161b22",
        "bg_hover": "#1c2129",
        "bg_selected": "#173a24",
        "fg_secondary": "#8b949e",
        "accent": "#3fb950",
        "accent_dark": "#2ea043",
        "accent_fg": "#06140a",
        "error": "#f85149",
        "warning": "#d29922",
        "success": "#3fb950",
        "info": "#58a6ff",
        "border": "#222a35",
        "button_bg": "#1a1e26",
        "button_fg": "#c9d3de",
        "button_hover": "#232b36",
        "entry_bg": "#161b22",
        "entry_fg": "#e6edf3",
        "entry_border": "#2b3542",
        "console_bg": "#0b0f14",
        "console_fg": "#c9d3de",
        "nav_active_bg": "#15251a",
        "table_header": "#161b22",
        "table_odd": "#0d1117",
        "table_even": "#12171e",
        "scrollbar_bg": "#161b22",
        "scrollbar_fg": "#2b3542",
    },
    "light": {
        "bg": "#ffffff",
        "fg": "#1f2328",
        "bg_secondary": "#f6f8fa",
        "bg_hover": "#eef1f4",
        "bg_selected": "#dafbe1",
        "fg_secondary": "#656d76",
        "accent": "#2da44e",
        "accent_dark": "#2c974b",
        "accent_fg": "#ffffff",
        "error": "#cf222e",
        "warning": "#9a6700",
        "success": "#2da44e",
        "info": "#0969da",
        "border": "#d0d7de",
        "button_bg": "#f6f8fa",
        "button_fg": "#24292f",
        "button_hover": "#eef1f4",
        "entry_bg": "#ffffff",
        "entry_fg": "#1f2328",
        "entry_border": "#d0d7de",
        "console_bg": "#f6f8fa",
        "console_fg": "#1f2328",
        "nav_active_bg": "#dafbe1",
        "table_header": "#f6f8fa",
        "table_odd": "#ffffff",
        "table_even": "#f6f8fa",
        "scrollbar_bg": "#f6f8fa",
        "scrollbar_fg": "#d0d7de",
    }
}

def _sync_ctk_appearance(theme):
    """Keep CustomTkinter's built-in widget chrome in step with our theme."""
    try:
        ctk.set_appearance_mode("light" if theme == "light" else "dark")
    except Exception:
        pass


class ThemeManager:
    """Theme manager for application"""

    def __init__(self, theme="dark"):
        self.current_theme = theme
        self.listeners = []
        _sync_ctk_appearance(theme)

    def get(self, key):
        """Get theme color"""
        return THEMES.get(self.current_theme, {}).get(key, "#000000")

    def get_all(self):
        """Get all theme colors"""
        return THEMES.get(self.current_theme, {})

    def set_theme(self, theme):
        """Change theme and notify listeners"""
        if theme in THEMES:
            self.current_theme = theme
            _sync_ctk_appearance(theme)
            self._notify_listeners()
    
    def toggle_theme(self):
        """Toggle between light and dark theme"""
        new_theme = "light" if self.current_theme == "dark" else "dark"
        self.set_theme(new_theme)
    
    def add_listener(self, callback):
        """Add listener for theme changes"""
        self.listeners.append(callback)
    
    def _notify_listeners(self):
        """Notify all listeners of theme change"""
        for callback in self.listeners:
            callback()

# Global theme manager instance (seeded from persisted preferences)
from gui.settings_store import load_settings as _load_settings

theme_manager = ThemeManager(_load_settings().get("theme", "dark"))

