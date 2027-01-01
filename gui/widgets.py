"""
Custom widgets with theme + translation support, built on CustomTkinter.

Each wrapper keeps the same constructor signature the views already use
(``text_key`` translation hook, ``secondary`` frames, ``font_size``/``bold``
labels, etc.) so view code stays close to its original shape. Colors are applied
explicitly from ``theme_manager`` and re-applied via listeners on theme changes;
``winfo_exists()`` / ``TclError`` guards prevent the view-switching crashes that
were fixed in the original Tkinter version.
"""

import tkinter as tk
from tkinter import ttk

import customtkinter as ctk

from gui.themes import theme_manager
from gui.translations import translator


def _font(size=10, bold=False):
    return ("Segoe UI", size, "bold" if bold else "normal")


class ThemedFrame(ctk.CTkFrame):
    """Themed container. ``secondary=True`` uses the card/background-2 color."""

    def __init__(self, parent, secondary=False, **kwargs):
        self.secondary = secondary
        kwargs.setdefault("corner_radius", 0)
        super().__init__(parent, fg_color=self._bg(), **kwargs)
        theme_manager.add_listener(self.apply_theme)

    def _bg(self):
        return theme_manager.get("bg_secondary") if self.secondary else theme_manager.get("bg")

    def apply_theme(self):
        try:
            if self.winfo_exists():
                self.configure(fg_color=self._bg())
        except tk.TclError:
            pass


class ThemedLabel(ctk.CTkLabel):
    """Label supporting a static ``text`` or a translatable ``text_key``."""

    def __init__(self, parent, text="", text_key=None, font_size=10, bold=False, **kwargs):
        self.text_key = text_key
        display_text = translator.get(text_key) if text_key else text
        super().__init__(
            parent,
            text=display_text,
            font=_font(font_size, bold),
            text_color=theme_manager.get("fg"),
            fg_color="transparent",
            **kwargs,
        )
        theme_manager.add_listener(self.apply_theme)
        if text_key:
            translator.add_listener(self.update_text)

    def apply_theme(self):
        try:
            if self.winfo_exists():
                self.configure(text_color=theme_manager.get("fg"))
        except tk.TclError:
            pass

    def update_text(self):
        try:
            if self.text_key and self.winfo_exists():
                self.configure(text=translator.get(self.text_key))
        except tk.TclError:
            pass


class ThemedButton(ctk.CTkButton):
    """Button whose ``text`` argument is treated as a translation key."""

    def __init__(self, parent, text="", command=None, **kwargs):
        self.text_key = text
        kwargs.setdefault("corner_radius", 8)
        kwargs.setdefault("anchor", "center")
        kwargs.setdefault("border_width", 1)
        super().__init__(
            parent,
            text=translator.get(text),
            command=command,
            font=_font(10, False),
            **kwargs,
        )
        self.apply_theme()
        theme_manager.add_listener(self.apply_theme)
        translator.add_listener(self.update_text)

    def apply_theme(self):
        try:
            if self.winfo_exists():
                self.configure(
                    fg_color=theme_manager.get("button_bg"),
                    hover_color=theme_manager.get("button_hover"),
                    text_color=theme_manager.get("button_fg"),
                    border_color=theme_manager.get("border"),
                )
        except tk.TclError:
            pass

    def update_text(self):
        try:
            if self.winfo_exists():
                self.configure(text=translator.get(self.text_key))
        except tk.TclError:
            pass


class AccentButton(ThemedButton):
    """Prominent button using the accent color."""

    def apply_theme(self):
        try:
            if self.winfo_exists():
                self.configure(
                    fg_color=theme_manager.get("accent"),
                    hover_color=theme_manager.get("accent_dark"),
                    text_color=theme_manager.get("accent_fg"),
                    border_color=theme_manager.get("accent"),
                )
        except tk.TclError:
            pass


class ThemedEntry(ctk.CTkEntry):
    """Single-line entry. Native ``get``/``insert``/``delete`` are reused."""

    def __init__(self, parent, placeholder="", **kwargs):
        kwargs.setdefault("corner_radius", 6)
        super().__init__(parent, placeholder_text=placeholder, font=_font(10), **kwargs)
        self.apply_theme()
        theme_manager.add_listener(self.apply_theme)

    def apply_theme(self):
        try:
            if self.winfo_exists():
                self.configure(
                    fg_color=theme_manager.get("entry_bg"),
                    text_color=theme_manager.get("entry_fg"),
                    border_color=theme_manager.get("entry_border"),
                )
        except tk.TclError:
            pass


class ThemedText(ctk.CTkTextbox):
    """
    Multi-line textbox (has its own scrollbar). ``height`` is in pixels.
    ``terminal=True`` gives it the darker console ground + mono ink used by the
    Hack output; otherwise it styles as a normal input (e.g. the notes editor).
    """

    def __init__(self, parent, height=200, terminal=False, **kwargs):
        self.terminal = terminal
        kwargs.setdefault("corner_radius", 8 if terminal else 6)
        super().__init__(parent, height=height, font=("Consolas", 12), wrap="word", **kwargs)
        self.apply_theme()
        theme_manager.add_listener(self.apply_theme)

    def apply_theme(self):
        try:
            if self.winfo_exists():
                if self.terminal:
                    self.configure(
                        fg_color=theme_manager.get("console_bg"),
                        text_color=theme_manager.get("console_fg"),
                        border_width=1,
                        border_color=theme_manager.get("entry_border"),
                    )
                else:
                    self.configure(
                        fg_color=theme_manager.get("entry_bg"),
                        text_color=theme_manager.get("entry_fg"),
                    )
        except tk.TclError:
            pass


class ThemedCheckbutton(ctk.CTkCheckBox):
    """Checkbox supporting a static ``text`` or translatable ``text_key``."""

    def __init__(self, parent, text="", text_key=None, variable=None, command=None, **kwargs):
        self.text_key = text_key
        display_text = translator.get(text_key) if text_key else text
        super().__init__(
            parent,
            text=display_text,
            variable=variable,
            command=command,
            onvalue=True,
            offvalue=False,
            font=_font(10),
            **kwargs,
        )
        self.apply_theme()
        theme_manager.add_listener(self.apply_theme)
        if text_key:
            translator.add_listener(self.update_text)

    def apply_theme(self):
        try:
            if self.winfo_exists():
                self.configure(
                    text_color=theme_manager.get("fg"),
                    fg_color=theme_manager.get("accent"),
                    hover_color=theme_manager.get("accent_dark"),
                )
        except tk.TclError:
            pass

    def update_text(self):
        try:
            if self.text_key and self.winfo_exists():
                self.configure(text=translator.get(self.text_key))
        except tk.TclError:
            pass


class ThemedOptionMenu(ctk.CTkButton):
    """
    Compact selector bound to a StringVar. Unlike CTkOptionMenu it opens a small,
    height-capped **scrollable** popup, so long lists (bandit1..33) don't spill a
    giant menu off-screen. Drop-in: same ``variable``/``values``/``command`` API.
    """

    ROW_H = 28
    MAX_H = 240

    def __init__(self, parent, variable=None, values=None, command=None, width=150, **kwargs):
        self._values = list(values or [])
        self._user_command = command
        self._variable = variable or tk.StringVar(value=(self._values[0] if self._values else ""))
        self._popup = None
        self._click_id = None
        super().__init__(
            parent, text=self._display(), width=width, height=30, anchor="w",
            corner_radius=8, border_width=1, command=self._toggle,
            font=("Consolas", 12), **kwargs,
        )
        self.apply_theme()
        theme_manager.add_listener(self.apply_theme)
        try:
            self._variable.trace_add("write", lambda *a: self._sync_text())
        except Exception:
            pass
        self.bind("<Destroy>", lambda e: self._close())

    # ---- value / label ----
    def _display(self):
        return f"{self._variable.get()}    ▾"

    def _sync_text(self):
        try:
            if self.winfo_exists():
                self.configure(text=self._display())
        except tk.TclError:
            pass

    def get(self):
        return self._variable.get()

    def set(self, value):
        self._variable.set(value)
        self._sync_text()

    def apply_theme(self):
        try:
            if self.winfo_exists():
                self.configure(
                    fg_color=theme_manager.get("entry_bg"),
                    hover_color=theme_manager.get("bg_hover"),
                    text_color=theme_manager.get("fg"),
                    border_color=theme_manager.get("entry_border"),
                )
        except tk.TclError:
            pass

    # ---- popup ----
    def _toggle(self):
        if self._popup is not None and self._popup.winfo_exists():
            self._close()
        else:
            self._open()

    def _open(self):
        pop = ctk.CTkToplevel(self)
        pop.overrideredirect(True)
        pop.after(10, lambda: pop.overrideredirect(True))  # CTk re-applies chrome; force again
        pop.attributes("-topmost", True)
        pop.configure(fg_color=theme_manager.get("entry_border"))
        self._popup = pop

        w = max(self.winfo_width(), 150)
        x = self.winfo_rootx()
        y = self.winfo_rooty() + self.winfo_height() + 3
        h = min(self.MAX_H, len(self._values) * self.ROW_H + 12)
        pop.geometry(f"{w}x{h}+{x}+{y}")

        frame = ctk.CTkScrollableFrame(
            pop, fg_color=theme_manager.get("bg_secondary"),
            corner_radius=8, border_width=1, border_color=theme_manager.get("entry_border"),
        )
        frame.pack(fill="both", expand=True)

        current = self._variable.get()
        for val in self._values:
            active = (val == current)
            ctk.CTkButton(
                frame, text=val, anchor="w", height=self.ROW_H - 4, corner_radius=6,
                fg_color=theme_manager.get("nav_active_bg") if active else "transparent",
                hover_color=theme_manager.get("bg_hover"),
                text_color=theme_manager.get("accent") if active else theme_manager.get("fg"),
                font=("Consolas", 12),
                command=lambda v=val: self._select(v),
            ).pack(fill="x", padx=4, pady=1)

        # close when clicking outside the button/popup, or on Escape
        root = self.winfo_toplevel()
        self._click_id = root.bind("<Button-1>", self._maybe_close, add="+")
        pop.bind("<Escape>", lambda e: self._close())
        pop.after(20, pop.focus_set)

    def _in_widget(self, w, px, py):
        try:
            wx, wy = w.winfo_rootx(), w.winfo_rooty()
            return wx <= px <= wx + w.winfo_width() and wy <= py <= wy + w.winfo_height()
        except tk.TclError:
            return False

    def _maybe_close(self, event):
        if self._popup is None or not self._popup.winfo_exists():
            return
        # a click on the button itself is handled by _toggle; ignore it here
        if self._in_widget(self, event.x_root, event.y_root):
            return
        if self._in_widget(self._popup, event.x_root, event.y_root):
            return
        self._close()

    def _close(self):
        if self._click_id is not None:
            try:
                self.winfo_toplevel().unbind("<Button-1>", self._click_id)
            except (tk.TclError, RuntimeError):
                pass
            self._click_id = None
        if self._popup is not None:
            try:
                if self._popup.winfo_exists():
                    self._popup.destroy()
            except tk.TclError:
                pass
            self._popup = None

    def _select(self, value):
        self._variable.set(value)
        self._sync_text()
        self._close()
        if self._user_command:
            try:
                self._user_command(value)
            except Exception:
                pass


class ThemedScrollbar(ctk.CTkScrollbar):
    """Scrollbar. Accepts the legacy ``orient`` kwarg used by the views."""

    def __init__(self, parent, **kwargs):
        if "orient" in kwargs:
            kwargs["orientation"] = kwargs.pop("orient")
        super().__init__(parent, **kwargs)


class ThemedTreeview(ttk.Treeview):
    """Themed table. ttk Treeview is retained (CustomTkinter has no table)."""

    def __init__(self, parent, columns=(), **kwargs):
        super().__init__(parent, columns=columns, show="headings", **kwargs)
        self.apply_theme()
        theme_manager.add_listener(self.apply_theme)

        for col in columns:
            self.heading(col, text=col)
            self.column(col, anchor=tk.W, width=150)

    def apply_theme(self):
        try:
            if self.winfo_exists():
                style = ttk.Style()
                style.theme_use("clam")
                style.configure(
                    "Treeview",
                    background=theme_manager.get("table_odd"),
                    foreground=theme_manager.get("fg"),
                    fieldbackground=theme_manager.get("table_odd"),
                    borderwidth=0,
                    rowheight=26,
                    font=("Segoe UI", 9),
                )
                style.configure(
                    "Treeview.Heading",
                    background=theme_manager.get("table_header"),
                    foreground=theme_manager.get("fg"),
                    borderwidth=1,
                    relief=tk.FLAT,
                    font=("Segoe UI", 10, "bold"),
                )
                style.map(
                    "Treeview",
                    background=[("selected", theme_manager.get("bg_selected"))],
                    foreground=[("selected", theme_manager.get("fg"))],
                )
                style.map(
                    "Treeview.Heading",
                    background=[("active", theme_manager.get("bg_hover"))],
                )
        except tk.TclError:
            pass
