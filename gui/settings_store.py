"""
Tiny persistence layer for GUI preferences (theme + language).

Stored as gui_settings.json in the project root so the choice survives restarts.
Kept dependency-free and isolated to avoid import cycles with themes/translations.
"""

import json
import os

_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_SETTINGS_PATH = os.path.join(_PROJECT_ROOT, "gui_settings.json")

_DEFAULTS = {"theme": "dark", "language": "es"}


def load_settings():
    """Return persisted settings merged over defaults. Never raises."""
    settings = dict(_DEFAULTS)
    try:
        with open(_SETTINGS_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            for key in _DEFAULTS:
                if key in data:
                    settings[key] = data[key]
    except (OSError, ValueError):
        pass  # Missing or malformed file -> use defaults
    return settings


def save_settings(theme=None, language=None):
    """Persist the given values, preserving any not provided. Never raises."""
    settings = load_settings()
    if theme is not None:
        settings["theme"] = theme
    if language is not None:
        settings["language"] = language
    try:
        with open(_SETTINGS_PATH, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=4)
    except OSError:
        pass
