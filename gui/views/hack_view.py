"""
Hack view for automated exploitation (with live, streaming console output).
"""

import tkinter as tk
import threading
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import customtkinter as ctk

from gui.widgets import ThemedFrame, ThemedLabel, ThemedButton, AccentButton, ThemedText, ThemedOptionMenu
from gui.themes import theme_manager
from gui.translations import translator
from gui import dialogs
import lib.constants as constants
import lib.data_utilities as data_utilities
import lib.exploitation_chain as ec


def _user_num(user):
    return int("".join(filter(str.isdigit, user)) or -1)


class _ConsoleStream:
    """File-like object that forwards complete lines to a callback as they arrive."""

    def __init__(self, emit):
        self._emit = emit
        self._buf = ""

    def write(self, s):
        self._buf += s
        while "\n" in self._buf:
            line, self._buf = self._buf.split("\n", 1)
            self._emit(line)
        return len(s)

    def flush(self):
        if self._buf:
            self._emit(self._buf)
            self._buf = ""


class HackView(ThemedFrame):
    """Hack/Exploitation view"""

    def __init__(self, parent):
        super().__init__(parent)
        self.is_running = False
        self._cancel_event = threading.Event()
        self.setup_ui()

    def setup_ui(self):
        title_frame = ThemedFrame(self)
        title_frame.pack(fill=tk.X, padx=30, pady=20)
        ThemedLabel(title_frame, text_key="hack_mode", font_size=24, bold=True).pack(anchor=tk.W)

        content_frame = ThemedFrame(self)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)

        self.create_user_selection(content_frame)
        self.create_output_console(content_frame)
        self.create_action_buttons(content_frame)

    def create_user_selection(self, parent):
        section = ThemedFrame(parent, secondary=True)
        section.pack(fill=tk.X, pady=10)

        ThemedLabel(section, text_key="select_target", font_size=12).pack(side=tk.LEFT, padx=10, pady=8)

        self.user_var = tk.StringVar(value="bandit1")
        users = constants.BANDIT_USERS[1:]  # Exclude bandit0
        self.user_dropdown = ThemedOptionMenu(section, variable=self.user_var, values=users)
        self.user_dropdown.pack(side=tk.LEFT, padx=10, pady=8)

        # Optional explicit start level (F3): "auto" picks the highest saved
        # credential <= target (current behaviour); a specific level runs
        # start -> target using that level's stored credentials.
        ThemedLabel(section, text_key="start_level", font_size=12).pack(side=tk.LEFT, padx=(20, 10), pady=8)
        self.from_var = tk.StringVar(value="auto")
        from_values = ["auto"] + list(constants.BANDIT_USERS)
        self.from_dropdown = ThemedOptionMenu(section, variable=self.from_var, values=from_values)
        self.from_dropdown.pack(side=tk.LEFT, padx=10, pady=8)

    def create_output_console(self, parent):
        console_frame = ThemedFrame(parent, secondary=True)
        console_frame.pack(fill=tk.BOTH, expand=True, pady=10)

        ThemedLabel(console_frame, text="Output:", font_size=12, bold=True).pack(anchor=tk.W, padx=10, pady=5)

        self.console = ThemedText(console_frame, height=320, terminal=True)
        self.console.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # Colored line tags (best-effort; plain text if unsupported)
        self._tags_ok = True
        try:
            self.console.tag_config("ok", foreground=theme_manager.get("accent"))
            self.console.tag_config("acc", foreground=theme_manager.get("accent"))
            self.console.tag_config("err", foreground=theme_manager.get("error"))
        except Exception:
            self._tags_ok = False

        self.console.configure(state="disabled")

    def create_action_buttons(self, parent):
        button_frame = ThemedFrame(parent)
        button_frame.pack(fill=tk.X, pady=10)

        self.start_btn = AccentButton(button_frame, text="start_hack", command=self.start_hack)
        self.start_btn.pack(side=tk.LEFT, padx=5)

        self.stop_btn = ThemedButton(button_frame, text="stop_hack", command=self.stop_hack)
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        try:
            self.stop_btn.configure(state="disabled")
        except tk.TclError:
            pass

        self.clear_btn = ThemedButton(button_frame, text="clear", command=self.clear_console)
        self.clear_btn.pack(side=tk.LEFT, padx=5)

        self.progress = ctk.CTkProgressBar(button_frame, mode="indeterminate", width=220)
        self.progress.pack(side=tk.LEFT, padx=15)
        self.progress.set(0)
        self._style_progress()
        theme_manager.add_listener(self._style_progress)

    def _style_progress(self):
        try:
            if self.progress.winfo_exists():
                self.progress.configure(
                    progress_color=theme_manager.get("accent"),
                    fg_color=theme_manager.get("bg_hover"),
                )
        except tk.TclError:
            pass

    # ---- console helpers -------------------------------------------------
    def _tag_for(self, text):
        """Pick a color tag for a log line based on its status marker."""
        if not self._tags_ok:
            return None
        if "[✓]" in text or "Reached target" in text:
            return "ok"
        if "[+]" in text or text.startswith("Next pass") or "Credentials for" in text:
            return "acc"
        low = text.lower()
        if "[✗]" in text or "[!]" in text or "[-]" in text or "error" in low or "no starting" in low:
            return "err"
        return None

    def write_to_console(self, text):
        """Write a line to the console (must run on the UI thread)."""
        try:
            if not self.console.winfo_exists():
                return
            self.console.configure(state="normal")
            tag = self._tag_for(text)
            if tag:
                self.console.insert(tk.END, text + "\n", tag)
            else:
                self.console.insert(tk.END, text + "\n")
            self.console.see(tk.END)
            self.console.configure(state="disabled")
        except tk.TclError:
            pass

    def write_to_console_safe(self, text):
        """Thread-safe: schedule the write on the Tk main loop."""
        try:
            self.after(0, self.write_to_console, text)
        except (tk.TclError, RuntimeError):
            pass

    def clear_console(self):
        try:
            self.console.configure(state="normal")
            self.console.delete("1.0", tk.END)
            self.console.configure(state="disabled")
        except tk.TclError:
            pass

    # ---- run control -----------------------------------------------------
    def _startable(self, target):
        """
        Inspect stored credentials without prompting.
        Returns (has_any, only_bandit0).
        """
        try:
            df = data_utilities.get_custom_data_json(
                as_list=False, is_print=False, fields=["user", "password", "sshkey"]
            )
            creds = df[(df["password"].str.len() > 0) | (df["sshkey"].str.len() > 0)]
            target_num = _user_num(target)
            avail = [u for u in creds["user"] if 0 <= _user_num(u) <= target_num]
            if not avail:
                return False, False
            return True, (avail == ["bandit0"])
        except Exception:
            # Let the worker handle it; assume_yes prevents any stdin hang.
            return True, False

    def start_hack(self):
        if self.is_running:
            dialogs.warning(
                self, translator.get("warning"),
                "Hack already in progress!" if translator.current_lang == "en"
                else "¡Hack ya en progreso!",
            )
            return

        target = self.user_var.get()
        if not target:
            dialogs.error(self, translator.get("error"), translator.get("select_target"))
            return

        from_sel = self.from_var.get()
        from_user = None if from_sel in ("auto", "") else from_sel

        if from_user:
            # Explicit start level (F3): only validate the range here; the worker
            # resolves the stored credentials and surfaces a clear error if that
            # level has none.
            if _user_num(from_user) > _user_num(target):
                dialogs.error(
                    self, translator.get("error"),
                    "Start level is above the target" if translator.current_lang == "en"
                    else "El nivel de inicio es superior al objetivo",
                )
                return
        else:
            has_any, only_bandit0 = self._startable(target)
            if not has_any:
                dialogs.error(
                    self, translator.get("error"),
                    "No starting credentials found" if translator.current_lang == "en"
                    else "No se encontraron credenciales iniciales",
                )
                return
            if only_bandit0:
                msg = ("Only bandit0 credentials found. Start exploitation from bandit0?"
                       if translator.current_lang == "en"
                       else "Solo hay credenciales de bandit0. ¿Iniciar la explotación desde bandit0?")
                if not dialogs.confirm(self, translator.get("confirm"), msg):
                    return

        self._cancel_event.clear()
        self.is_running = True
        self.start_btn.configure(state="disabled")
        try:
            self.stop_btn.configure(state="normal")
        except tk.TclError:
            pass
        try:
            self.user_dropdown.configure(state="disabled")
            self.from_dropdown.configure(state="disabled")
        except tk.TclError:
            pass
        self.progress.start()
        self.clear_console()
        self.write_to_console(f"[*] Starting exploitation for {target}...")

        thread = threading.Thread(target=self.run_hack, args=(target, from_user), daemon=True)
        thread.start()

    def stop_hack(self):
        """Request cancellation; the chain stops at the next level boundary (F1)."""
        if not self.is_running:
            return
        self._cancel_event.set()
        self.write_to_console(f"[!] {translator.get('stopping')}")
        try:
            self.stop_btn.configure(state="disabled")
        except tk.TclError:
            pass

    def _show_message(self, kind, title, message):
        def _show():
            if kind == "info":
                dialogs.info(self, title, message)
            elif kind == "warning":
                dialogs.warning(self, title, message)
            else:
                dialogs.error(self, title, message)
        try:
            self.after(0, _show)
        except (tk.TclError, RuntimeError):
            pass

    def _finish_hack(self):
        self.is_running = False
        try:
            self.progress.stop()
            self.progress.set(0)
        except tk.TclError:
            pass
        try:
            if self.start_btn.winfo_exists():
                self.start_btn.configure(state="normal")
            self.user_dropdown.configure(state="normal")
            self.from_dropdown.configure(state="normal")
            self.stop_btn.configure(state="disabled")
        except tk.TclError:
            pass

    def run_hack(self, target, from_user=None):
        """Run hack in a background thread, streaming stdout live to the console."""
        import traceback as tb
        old_stdout = sys.stdout
        stream = _ConsoleStream(self.write_to_console_safe)
        try:
            sys.stdout = stream  # lib uses print(); stream forwards each line live
            if from_user:
                secret, is_sshkey = ec.get_credentials_for_user(from_user)
                start_user, start_password = from_user, secret
            else:
                start_user, start_password, is_sshkey = ec.get_starting_user(target, assume_yes=True)

            if start_user and start_password:
                ec.exploit_from_to(start_user, start_password, is_sshkey, target,
                                   cancel_event=self._cancel_event)
                stream.flush()
                if self._cancel_event.is_set():
                    self.write_to_console_safe(f"[!] {translator.get('hack_cancelled')}")
                    self._show_message("warning", translator.get("warning"),
                                       translator.get("hack_cancelled"))
                else:
                    self.write_to_console_safe(f"[✓] {translator.get('hack_success')}")
                    self._show_message("info", translator.get("success"), translator.get("hack_success"))
            else:
                stream.flush()
                self.write_to_console_safe("[✗] No starting credentials found")
                self._show_message(
                    "error",
                    translator.get("error"),
                    "No starting credentials found" if translator.current_lang == "en"
                    else "No se encontraron credenciales iniciales",
                )
        except Exception as e:
            stream.flush()
            self.write_to_console_safe(f"[✗] Error: {str(e)}")
            self.write_to_console_safe(tb.format_exc())
            self._show_message(
                "error",
                translator.get("error"),
                f"{translator.get('hack_error')}: {str(e)}",
            )
        finally:
            sys.stdout = old_stdout
            try:
                self.after(0, self._finish_hack)
            except (tk.TclError, RuntimeError):
                self.is_running = False
