"""
Progress dashboard (F5): how many Bandit levels have stored credentials.
"""

import tkinter as tk
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import customtkinter as ctk

from gui.widgets import ThemedFrame, ThemedLabel, AccentButton
from gui.themes import theme_manager
from gui.translations import translator
from gui import dialogs
import lib.data_utilities as data_utilities


class ProgressView(ThemedFrame):
    """Read-only summary of solved (credential-bearing) vs pending levels."""

    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()
        self.load()

    def setup_ui(self):
        title_frame = ThemedFrame(self)
        title_frame.pack(fill=tk.X, padx=30, pady=20)
        ThemedLabel(title_frame, text_key="progress", font_size=24, bold=True).pack(anchor=tk.W)

        body = ThemedFrame(self, secondary=True)
        body.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)

        self.count_label = ThemedLabel(body, text="", font_size=16, bold=True)
        self.count_label.pack(anchor=tk.W, padx=15, pady=(15, 5))

        self.bar = ctk.CTkProgressBar(body, width=420)
        self.bar.pack(anchor=tk.W, padx=15, pady=5)
        self.bar.set(0)
        self._style_bar()
        theme_manager.add_listener(self._style_bar)

        ThemedLabel(body, text_key="solved", font_size=13, bold=True).pack(anchor=tk.W, padx=15, pady=(18, 2))
        self.solved_label = ThemedLabel(body, text="-", font_size=12, wraplength=900)
        self.solved_label.pack(anchor=tk.W, padx=15)

        ThemedLabel(body, text_key="pending", font_size=13, bold=True).pack(anchor=tk.W, padx=15, pady=(18, 2))
        self.pending_label = ThemedLabel(body, text="-", font_size=12, wraplength=900)
        self.pending_label.pack(anchor=tk.W, padx=15)

        AccentButton(body, text="refresh", command=self.load).pack(anchor=tk.W, padx=15, pady=18)

    def _style_bar(self):
        try:
            if self.bar.winfo_exists():
                self.bar.configure(
                    progress_color=theme_manager.get("accent"),
                    fg_color=theme_manager.get("bg_hover"),
                )
        except tk.TclError:
            pass

    def load(self):
        try:
            summary = data_utilities.get_progress_summary()
        except Exception as e:
            dialogs.error(self, translator.get("error"), str(e))
            return

        total = summary["total"] or 0
        done = summary["solved_count"]
        try:
            self.count_label.configure(text=translator.get("progress_count", count=done, total=total))
            self.bar.set((done / total) if total else 0)
            self.solved_label.configure(text=", ".join(summary["solved"]) or "-")
            self.pending_label.configure(text=", ".join(summary["pending"]) or "-")
        except tk.TclError:
            pass
