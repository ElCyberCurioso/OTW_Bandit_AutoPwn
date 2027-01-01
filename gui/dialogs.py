"""
Themed modal dialogs that match the app (replaces tkinter.messagebox).

Public helpers mirror messagebox semantics:
    info(parent, title, message)      -> None
    error(parent, title, message)     -> None
    warning(parent, title, message)   -> None
    confirm(parent, title, message)   -> bool   (Yes / No)
    ok_cancel(parent, title, message) -> bool   (OK / Cancel)
"""

import tkinter as tk
import customtkinter as ctk

from gui.themes import theme_manager
from gui.translations import translator

# kind -> (semantic color token, glyph, glyph text color)
_KINDS = {
    "info":     ("info",    "i", "#ffffff"),
    "success":  ("accent",  "✓", "#06140a"),
    "warning":  ("warning", "!", "#1a1200"),
    "error":    ("error",   "✕", "#ffffff"),
    "question": ("accent",  "?", "#06140a"),
}


class _Dialog(ctk.CTkToplevel):
    WIDTH = 420

    def __init__(self, parent, title, message, kind, buttons):
        super().__init__(parent)
        self.result = False
        self._parent = parent

        self.overrideredirect(True)
        self.after(10, lambda: self.overrideredirect(True))  # CTk re-adds chrome
        self.attributes("-topmost", True)
        # 1px border via an outer frame
        self.configure(fg_color=theme_manager.get("border"))

        card = ctk.CTkFrame(
            self, fg_color=theme_manager.get("bg"), corner_radius=12,
            border_width=0,
        )
        card.pack(fill="both", expand=True, padx=1, pady=1)

        color_token, glyph, gtext = _KINDS.get(kind, _KINDS["info"])
        head = ctk.CTkFrame(card, fg_color="transparent")
        head.pack(fill="x", padx=22, pady=(20, 8))
        ctk.CTkLabel(
            head, text=glyph, width=30, height=30, corner_radius=15,
            fg_color=theme_manager.get(color_token), text_color=gtext,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")
        ctk.CTkLabel(
            head, text=title, font=("Segoe UI", 15, "bold"),
            text_color=theme_manager.get("fg"),
        ).pack(side="left", padx=12)

        ctk.CTkLabel(
            card, text=message, justify="left", wraplength=self.WIDTH - 56,
            font=("Segoe UI", 12), text_color=theme_manager.get("fg_secondary"),
        ).pack(fill="x", anchor="w", padx=22, pady=(2, 18))

        bar = ctk.CTkFrame(card, fg_color="transparent")
        bar.pack(fill="x", padx=22, pady=(0, 20))
        primary_btn = None
        for label_key, is_primary, value in buttons:
            if is_primary:
                btn = ctk.CTkButton(
                    bar, text=translator.get(label_key), width=104, height=34,
                    corner_radius=8, font=("Segoe UI", 12, "bold"),
                    fg_color=theme_manager.get("accent"),
                    hover_color=theme_manager.get("accent_dark"),
                    text_color=theme_manager.get("accent_fg"),
                    command=lambda v=value: self._done(v),
                )
                primary_btn = btn
            else:
                btn = ctk.CTkButton(
                    bar, text=translator.get(label_key), width=104, height=34,
                    corner_radius=8, font=("Segoe UI", 12), border_width=1,
                    fg_color="transparent",
                    hover_color=theme_manager.get("bg_hover"),
                    text_color=theme_manager.get("fg"),
                    border_color=theme_manager.get("border"),
                    command=lambda v=value: self._done(v),
                )
            btn.pack(side="right", padx=(8, 0))

        self.bind("<Escape>", lambda e: self._done(False))
        if primary_btn is not None:
            self.bind("<Return>", lambda e: self._done(buttons[0][2]))

        self._center()
        self.transient(parent)
        self.grab_set()
        self.after(30, self.focus_force)
        self.wait_window(self)

    def _center(self):
        self.update_idletasks()
        w, h = self.WIDTH, self.winfo_reqheight()
        try:
            px, py = self._parent.winfo_rootx(), self._parent.winfo_rooty()
            pw, ph = self._parent.winfo_width(), self._parent.winfo_height()
            x = px + (pw - w) // 2
            y = py + (ph - h) // 2
        except tk.TclError:
            x = (self.winfo_screenwidth() - w) // 2
            y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

    def _done(self, value):
        self.result = bool(value)
        try:
            self.grab_release()
        except tk.TclError:
            pass
        self.destroy()


def _run(parent, title, message, kind, buttons):
    try:
        return _Dialog(parent, title, message, kind, buttons).result
    except tk.TclError:
        return False


def info(parent, title, message):
    _run(parent, title, message, "success", [("ok", True, True)])


def error(parent, title, message):
    _run(parent, title, message, "error", [("ok", True, True)])


def warning(parent, title, message):
    _run(parent, title, message, "warning", [("ok", True, True)])


def confirm(parent, title, message):
    return _run(parent, title, message, "question",
                [("yes", True, True), ("no", False, False)])


def ok_cancel(parent, title, message):
    return _run(parent, title, message, "question",
                [("ok", True, True), ("cancel", False, False)])
