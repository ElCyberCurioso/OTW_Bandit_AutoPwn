"""
Settings view for configuration (theme + language, persisted across restarts).
"""

import tkinter as tk

from gui.widgets import ThemedFrame, ThemedLabel, ThemedButton, AccentButton
from gui.themes import theme_manager
from gui.translations import translator
from gui.settings_store import save_settings


class SettingsView(ThemedFrame):
    """Settings configuration view"""

    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        """Setup user interface"""
        title_frame = ThemedFrame(self)
        title_frame.pack(fill=tk.X, padx=30, pady=20)

        ThemedLabel(title_frame, text_key="settings", font_size=24, bold=True).pack(anchor=tk.W)

        content_frame = ThemedFrame(self, secondary=True)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

        self.create_language_section(content_frame)
        self.create_theme_section(content_frame)

    def create_language_section(self, parent):
        """Create language selection section"""
        section = ThemedFrame(parent, secondary=True)
        section.pack(fill=tk.X, padx=20, pady=20)

        ThemedLabel(section, text_key="language", font_size=16, bold=True).pack(anchor=tk.W, pady=10)

        lang_frame = ThemedFrame(section, secondary=True)
        lang_frame.pack(fill=tk.X, pady=10)

        AccentButton(lang_frame, text="spanish", command=lambda: self.change_language("es")).pack(side=tk.LEFT, padx=5)
        ThemedButton(lang_frame, text="english", command=lambda: self.change_language("en")).pack(side=tk.LEFT, padx=5)

        self.lang_indicator = ThemedLabel(
            section,
            text=f"Current: {translator.current_lang.upper()}",
            font_size=10,
        )
        self.lang_indicator.pack(anchor=tk.W, pady=5)

    def create_theme_section(self, parent):
        """Create theme selection section"""
        section = ThemedFrame(parent, secondary=True)
        section.pack(fill=tk.X, padx=20, pady=20)

        ThemedLabel(section, text_key="theme", font_size=16, bold=True).pack(anchor=tk.W, pady=10)

        theme_frame = ThemedFrame(section, secondary=True)
        theme_frame.pack(fill=tk.X, pady=10)

        AccentButton(theme_frame, text="dark_theme", command=lambda: self.change_theme("dark")).pack(side=tk.LEFT, padx=5)
        ThemedButton(theme_frame, text="light_theme", command=lambda: self.change_theme("light")).pack(side=tk.LEFT, padx=5)

        self.theme_indicator = ThemedLabel(
            section,
            text=f"Current: {theme_manager.current_theme.capitalize()}",
            font_size=10,
        )
        self.theme_indicator.pack(anchor=tk.W, pady=5)

    def change_language(self, lang):
        """Change application language and persist it."""
        translator.set_language(lang)
        save_settings(language=lang)
        try:
            if self.lang_indicator.winfo_exists():
                self.lang_indicator.configure(text=f"Current: {lang.upper()}")
        except (tk.TclError, AttributeError):
            pass

    def change_theme(self, theme):
        """Change application theme and persist it."""
        theme_manager.set_theme(theme)
        save_settings(theme=theme)
        try:
            if self.theme_indicator.winfo_exists():
                self.theme_indicator.configure(text=f"Current: {theme.capitalize()}")
        except (tk.TclError, AttributeError):
            pass
