"""
Main window for the GUI application (CustomTkinter).
"""

import tkinter as tk
import webbrowser
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import customtkinter as ctk

from gui.themes import theme_manager
from gui.translations import translator
from gui.widgets import ThemedFrame, ThemedLabel, ThemedButton, AccentButton
from gui import dialogs

AUTHOR = "ElCyberCurioso"
AUTHOR_URL = "https://github.com/ElCyberCurioso"


class MainWindow(ctk.CTk):
    """Main application window"""

    SIDEBAR_WIDTH = 250

    def __init__(self):
        super().__init__()

        # Window configuration
        self.title(translator.get("app_title"))
        self.geometry("1200x700")
        self.minsize(1000, 600)

        self.current_view = None

        # Layout: fixed sidebar (col 0) + expanding content (col 1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.setup_ui()

        self.apply_theme()
        theme_manager.add_listener(self.apply_theme)
        translator.add_listener(self.update_texts)

        self.center_window()
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def center_window(self):
        """Center window on screen"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'+{x}+{y}')

    def setup_ui(self):
        """Setup user interface"""
        self.create_sidebar()
        self.create_content_area()
        self.create_footer()
        self.show_welcome()

    def create_sidebar(self):
        """Create sidebar with navigation"""
        self.nav_items = {}
        self.active_key = None

        self.sidebar = ThemedFrame(self, secondary=True, width=self.SIDEBAR_WIDTH)
        self.sidebar.grid(row=0, column=0, rowspan=2, sticky="nsw")
        self.sidebar.grid_propagate(False)
        self.sidebar.pack_propagate(False)

        self.create_brand(self.sidebar)
        self.create_separator(self.sidebar)

        # Navigation
        self.nav_frame = ThemedFrame(self.sidebar, secondary=True)
        self.nav_frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=10)

        nav_config = [
            ("hack", "hack_user", self.show_hack),
            ("list", "list_info", self.show_list),
            ("progress", "progress", self.show_progress),
            ("edit", "edit_info", self.show_edit),
            ("delete", "delete_info", self.show_delete),
            ("export", "export_info", self.show_export),
        ]
        for key, text_key, command in nav_config:
            self.create_nav_item(self.nav_frame, key, text_key, command)

        self.create_separator(self.sidebar)

        foot = ThemedFrame(self.sidebar, secondary=True)
        foot.pack(fill=tk.X, padx=12, pady=(4, 14))
        self.create_nav_item(foot, "settings", "settings", self.show_settings)
        self.create_nav_item(foot, "exit", "exit", self.on_closing)

        theme_manager.add_listener(self._style_nav)
        self._style_nav()

    def create_brand(self, parent):
        """Brand block: accent mark + product name + subtitle."""
        brand = ThemedFrame(parent, secondary=True)
        brand.pack(fill=tk.X, padx=16, pady=(20, 14))

        self.brand_mark = ctk.CTkLabel(
            brand, text=">_", width=32, height=32, corner_radius=8,
            font=("Consolas", 14, "bold"),
            fg_color=theme_manager.get("accent"),
            text_color=theme_manager.get("accent_fg"),
        )
        self.brand_mark.pack(side=tk.LEFT)

        name_box = ThemedFrame(brand, secondary=True)
        name_box.pack(side=tk.LEFT, padx=10)
        self.logo_label = ThemedLabel(name_box, text="AutoPwn", font_size=15, bold=True)
        self.logo_label.pack(anchor="w")
        self.brand_sub = ctk.CTkLabel(
            name_box, text="BANDIT", font=("Consolas", 9, "bold"),
            text_color=theme_manager.get("fg_secondary"),
        )
        self.brand_sub.pack(anchor="w")

    def create_nav_item(self, parent, key, text_key, command):
        """A nav row: a 3px accent bar (active only) + a left-aligned button."""
        row = ThemedFrame(parent, secondary=True, height=40)
        row.pack(fill=tk.X, pady=3)
        row.pack_propagate(False)

        bar = ctk.CTkFrame(row, width=3, corner_radius=2, fg_color="transparent")
        bar.pack(side=tk.LEFT, fill=tk.Y, pady=7)

        btn = ctk.CTkButton(
            row, text=translator.get(text_key), anchor="w", corner_radius=8,
            height=34, fg_color="transparent", border_width=0, command=command,
            font=("Segoe UI", 13),
        )
        btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(6, 0))

        item = {"key": key, "row": row, "bar": bar, "btn": btn, "text_key": text_key}
        self.nav_items[key] = item
        translator.add_listener(lambda i=item: self._retext_nav(i))
        return item

    def _retext_nav(self, item):
        try:
            if item["btn"].winfo_exists():
                item["btn"].configure(text=translator.get(item["text_key"]))
        except tk.TclError:
            pass

    def set_active(self, key):
        """Highlight the nav item for the current view."""
        self.active_key = key
        self._style_nav()

    def _style_nav(self):
        """Restyle nav + brand for the current theme and active item."""
        for key, item in self.nav_items.items():
            active = (key == self.active_key)
            try:
                if not item["btn"].winfo_exists():
                    continue
                item["bar"].configure(
                    fg_color=theme_manager.get("accent") if active else "transparent"
                )
                item["btn"].configure(
                    fg_color=theme_manager.get("nav_active_bg") if active else "transparent",
                    hover_color=theme_manager.get("bg_hover"),
                    text_color=theme_manager.get("fg") if active else theme_manager.get("fg_secondary"),
                )
            except tk.TclError:
                pass
        try:
            self.brand_mark.configure(
                fg_color=theme_manager.get("accent"),
                text_color=theme_manager.get("accent_fg"),
            )
            self.brand_sub.configure(text_color=theme_manager.get("fg_secondary"))
        except (tk.TclError, AttributeError):
            pass

    def create_separator(self, parent):
        """Create visual separator"""
        sep = ctk.CTkFrame(parent, height=2, corner_radius=0, fg_color=theme_manager.get("border"))
        sep.pack(fill=tk.X, padx=12, pady=8)

    def create_content_area(self):
        """Create content area for views"""
        self.content_frame = ThemedFrame(self)
        self.content_frame.grid(row=0, column=1, sticky="nsew")

    def create_footer(self):
        """Persistent bottom-right credit linking to the author's GitHub."""
        self.footerbar = ThemedFrame(self, secondary=True, height=34)
        self.footerbar.grid(row=1, column=1, sticky="ew")
        self.footerbar.grid_propagate(False)
        self.footerbar.pack_propagate(False)

        self.credit_btn = ctk.CTkButton(
            self.footerbar, text=f"Created by {AUTHOR}  ↗",
            command=self._open_author, height=24, corner_radius=6,
            fg_color="transparent", border_width=0,
            hover_color=theme_manager.get("bg_hover"),
            text_color=theme_manager.get("fg_secondary"),
            font=("Segoe UI", 11),
        )
        self.credit_btn.pack(side=tk.RIGHT, padx=14, pady=5)
        theme_manager.add_listener(self._style_footer)

    def _style_footer(self):
        try:
            if self.credit_btn.winfo_exists():
                self.credit_btn.configure(
                    hover_color=theme_manager.get("bg_hover"),
                    text_color=theme_manager.get("fg_secondary"),
                )
        except tk.TclError:
            pass

    def _open_author(self):
        try:
            webbrowser.open(AUTHOR_URL)
        except Exception:
            pass

    def clear_content(self):
        """Clear current content"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def show_welcome(self):
        """Show welcome view"""
        self.clear_content()

        welcome_frame = ThemedFrame(self.content_frame)
        welcome_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=50)

        ThemedLabel(welcome_frame, text_key="app_title", font_size=32, bold=True).pack(pady=20)
        ThemedLabel(
            welcome_frame,
            text="Automated exploitation tool for OverTheWire Bandit",
            font_size=14,
        ).pack(pady=10)
        ThemedLabel(
            welcome_frame,
            text="Select an option from the sidebar to get started",
            font_size=12,
        ).pack(pady=30)

        actions_frame = ThemedFrame(welcome_frame)
        actions_frame.pack(pady=20)
        AccentButton(actions_frame, text="hack_user", command=self.show_hack).pack(side=tk.LEFT, padx=10)
        ThemedButton(actions_frame, text="list_info", command=self.show_list).pack(side=tk.LEFT, padx=10)

    def _show_view(self, view_cls, key):
        self.set_active(key)
        self.clear_content()
        self.current_view = view_cls(self.content_frame)
        self.current_view.pack(fill=tk.BOTH, expand=True)

    def show_hack(self):
        from gui.views.hack_view import HackView
        self._show_view(HackView, "hack")

    def show_list(self):
        from gui.views.list_view import ListView
        self._show_view(ListView, "list")

    def show_progress(self):
        from gui.views.progress_view import ProgressView
        self._show_view(ProgressView, "progress")

    def show_edit(self):
        from gui.views.edit_view import EditView
        self._show_view(EditView, "edit")

    def show_delete(self):
        from gui.views.delete_view import DeleteView
        self._show_view(DeleteView, "delete")

    def show_export(self):
        from gui.views.export_view import ExportView
        self._show_view(ExportView, "export")

    def show_settings(self):
        from gui.views.settings_view import SettingsView
        self._show_view(SettingsView, "settings")

    def apply_theme(self):
        """Apply current theme to window"""
        try:
            if self.winfo_exists():
                self.configure(fg_color=theme_manager.get("bg"))
        except tk.TclError:
            pass

    def update_texts(self):
        """Update title on language change"""
        try:
            if self.winfo_exists():
                self.title(translator.get("app_title"))
        except tk.TclError:
            pass

    def on_closing(self):
        """Handle window closing"""
        msg = ("Are you sure you want to exit?" if translator.current_lang == "en"
               else "¿Está seguro de que desea salir?")
        if dialogs.ok_cancel(self, translator.get("exit"), msg):
            self.destroy()


def main():
    """Main entry point"""
    app = MainWindow()
    app.mainloop()


if __name__ == "__main__":
    main()
