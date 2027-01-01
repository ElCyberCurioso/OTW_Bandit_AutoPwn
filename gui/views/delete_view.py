"""
Delete view for removing user information.
"""

import tkinter as tk
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from gui.widgets import (
    ThemedFrame, ThemedLabel, ThemedButton, ThemedOptionMenu,
)
from gui.translations import translator
from gui import dialogs
import lib.constants as constants
import lib.data_utilities as data_utilities


class DeleteView(ThemedFrame):
    """Delete user information view"""

    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        title_frame = ThemedFrame(self)
        title_frame.pack(fill=tk.X, padx=30, pady=20)
        ThemedLabel(title_frame, text_key="delete_info", font_size=24, bold=True).pack(anchor=tk.W)

        content_frame = ThemedFrame(self, secondary=True)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

        self.create_user_selection(content_frame)
        self.create_delete_options(content_frame)

    def create_user_selection(self, parent):
        section = ThemedFrame(parent, secondary=True)
        section.pack(fill=tk.X, padx=20, pady=10)

        ThemedLabel(section, text_key="select_user", font_size=14, bold=True).pack(anchor=tk.W, pady=5)

        self.user_var = tk.StringVar(value="bandit1")
        users = constants.BANDIT_USERS[1:]
        ThemedOptionMenu(section, variable=self.user_var, values=users).pack(anchor=tk.W, pady=5)

    def create_delete_options(self, parent):
        options_frame = ThemedFrame(parent, secondary=True)
        options_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        warning_text = "⚠️ " + ("These actions cannot be undone" if translator.current_lang == "en"
                                 else "Estas acciones no se pueden deshacer")
        ThemedLabel(options_frame, text=warning_text, font_size=11).pack(anchor=tk.W, pady=10)

        buttons = [
            ("delete_password", ["password"]),
            ("delete_temp_folder", ["temp_folder"]),
            ("delete_notes", ["notes"]),
            ("delete_sshkey", ["sshkey"]),
        ]
        for text_key, fields in buttons:
            btn_frame = ThemedFrame(options_frame, secondary=True)
            btn_frame.pack(fill=tk.X, pady=8)
            ThemedLabel(btn_frame, text_key=text_key, font_size=12).pack(side=tk.LEFT, padx=10)
            ThemedButton(
                btn_frame,
                text="delete",
                command=lambda f=fields: self.delete_fields(f),
            ).pack(side=tk.RIGHT, padx=10)

    def delete_fields(self, fields):
        """Delete specified fields after a single GUI confirmation."""
        user = self.user_var.get()

        field_names = ", ".join([translator.get(f) for f in fields])
        confirm_msg = f"{translator.get('confirm_delete')}\n\nUser: {user}\nFields: {field_names}"
        if not dialogs.confirm(self, translator.get("confirm"), confirm_msg):
            return

        try:
            # is_automated=True: the GUI already confirmed, so the lib must not
            # block on a stdin prompt.
            data_utilities.delete_info_for_user(user, fields, is_automated=True)
            dialogs.info(self, translator.get("success"), translator.get("delete_success"))
        except Exception as e:
            dialogs.error(self, translator.get("error"), f"{translator.get('delete_error')}: {str(e)}")
