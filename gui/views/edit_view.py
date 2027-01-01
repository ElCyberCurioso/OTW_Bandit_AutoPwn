"""
Edit view for modifying user information.
"""

import tkinter as tk
from tkinter import filedialog
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from gui.widgets import (
    ThemedFrame, ThemedLabel, ThemedButton, AccentButton,
    ThemedEntry, ThemedText, ThemedOptionMenu,
)
from gui.translations import translator
from gui import dialogs
import lib.constants as constants
import lib.data_utilities as data_utilities


class EditView(ThemedFrame):
    """Edit user information view"""

    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        title_frame = ThemedFrame(self)
        title_frame.pack(fill=tk.X, padx=30, pady=20)
        ThemedLabel(title_frame, text_key="edit_info", font_size=24, bold=True).pack(anchor=tk.W)

        content_frame = ThemedFrame(self, secondary=True)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

        self.create_user_selection(content_frame)
        self.create_edit_options(content_frame)

    def create_user_selection(self, parent):
        section = ThemedFrame(parent, secondary=True)
        section.pack(fill=tk.X, padx=20, pady=10)

        ThemedLabel(section, text_key="select_user", font_size=14, bold=True).pack(anchor=tk.W, pady=5)

        self.user_var = tk.StringVar(value="bandit1")
        users = constants.BANDIT_USERS[1:]
        ThemedOptionMenu(section, variable=self.user_var, values=users).pack(anchor=tk.W, pady=5)

    def create_edit_options(self, parent):
        options_frame = ThemedFrame(parent, secondary=True)
        options_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.create_edit_field(options_frame, "update_password", self.update_password)
        self.create_edit_field(options_frame, "update_temp_folder", self.update_temp_folder)
        self.create_edit_field(options_frame, "update_notes", self.update_notes, is_text=True)
        self.create_sshkey_field(options_frame)

    def create_edit_field(self, parent, title_key, command, is_text=False):
        field_frame = ThemedFrame(parent, secondary=True)
        field_frame.pack(fill=tk.X, pady=8)

        ThemedLabel(field_frame, text_key=title_key, font_size=12, bold=True).pack(anchor=tk.W, pady=5)

        input_frame = ThemedFrame(field_frame, secondary=True)
        input_frame.pack(fill=tk.X, pady=5)

        if is_text:
            entry = ThemedText(input_frame, height=90)
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        else:
            entry = ThemedEntry(input_frame)
            entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        AccentButton(input_frame, text="save", command=lambda: command(entry)).pack(side=tk.LEFT, padx=5)

    def create_sshkey_field(self, parent):
        field_frame = ThemedFrame(parent, secondary=True)
        field_frame.pack(fill=tk.X, pady=8)

        ThemedLabel(field_frame, text_key="update_sshkey", font_size=12, bold=True).pack(anchor=tk.W, pady=5)

        input_frame = ThemedFrame(field_frame, secondary=True)
        input_frame.pack(fill=tk.X, pady=5)

        self.sshkey_entry = ThemedEntry(input_frame)
        self.sshkey_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        ThemedButton(input_frame, text="...", command=self.browse_sshkey, width=40).pack(side=tk.LEFT, padx=5)
        AccentButton(input_frame, text="save", command=self.update_sshkey).pack(side=tk.LEFT, padx=5)

    def browse_sshkey(self):
        filename = filedialog.askopenfilename(
            title=translator.get("select_sshkey_file"),
            filetypes=[("All files", "*.*"), ("SSH keys", "id_rsa*")],
        )
        if filename:
            self.sshkey_entry.delete(0, tk.END)
            self.sshkey_entry.insert(0, filename)

    def _save(self, new_value_is_empty, save_call, clear_call):
        """Shared save flow: validate -> call lib (automated) -> notify."""
        if new_value_is_empty:
            dialogs.warning(self, translator.get("warning"), translator.get("invalid_input"))
            return
        try:
            save_call()
            dialogs.info(self, translator.get("success"), translator.get("changes_saved"))
            clear_call()
        except Exception as e:
            dialogs.error(self, translator.get("error"), f"Error: {str(e)}")

    def update_password(self, entry):
        user = self.user_var.get()
        password = entry.get()
        self._save(
            not password,
            lambda: data_utilities.update_info_for_user(user, is_automated=True, new_password=password),
            lambda: entry.delete(0, tk.END),
        )

    def update_temp_folder(self, entry):
        user = self.user_var.get()
        temp_folder = entry.get()
        self._save(
            not temp_folder,
            lambda: data_utilities.update_info_for_user(user, is_automated=True, new_temp_folder=temp_folder),
            lambda: entry.delete(0, tk.END),
        )

    def update_notes(self, text_widget):
        user = self.user_var.get()
        notes = text_widget.get("1.0", tk.END).strip()
        self._save(
            not notes,
            lambda: data_utilities.update_info_for_user(user, is_automated=True, new_notes=notes),
            lambda: text_widget.delete("1.0", tk.END),
        )

    def update_sshkey(self):
        user = self.user_var.get()
        sshkey_file = self.sshkey_entry.get()

        if not sshkey_file or not os.path.isfile(sshkey_file):
            dialogs.warning(
                self, translator.get("warning"),
                "Invalid file" if translator.current_lang == "en" else "Archivo inválido",
            )
            return
        self._save(
            False,
            lambda: data_utilities.update_info_for_user(user, is_automated=True, new_sshkey=sshkey_file),
            lambda: self.sshkey_entry.delete(0, tk.END),
        )
