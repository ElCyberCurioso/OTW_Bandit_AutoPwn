"""
Export view for exporting user information.
"""

import tkinter as tk
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from gui.widgets import (
    ThemedFrame, ThemedLabel, ThemedButton, AccentButton,
    ThemedEntry, ThemedCheckbutton, ThemedOptionMenu,
)
from gui.translations import translator
from gui import dialogs
import lib.constants as constants
import lib.export_utilities as export_utilities

ALL_FIELDS = ["user", "password", "details", "tags", "url", "sshkey", "temp_folder", "notes"]


class ExportView(ThemedFrame):
    """Export information view"""

    def __init__(self, parent):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        title_frame = ThemedFrame(self)
        title_frame.pack(fill=tk.X, padx=30, pady=20)
        ThemedLabel(title_frame, text_key="export_info", font_size=24, bold=True).pack(anchor=tk.W)

        content_frame = ThemedFrame(self, secondary=True)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

        self.create_field_selection(content_frame)
        self.create_export_options(content_frame)

    def create_field_selection(self, parent):
        section = ThemedFrame(parent, secondary=True)
        section.pack(fill=tk.X, padx=20, pady=10)

        # User filter (CLI parity with `export [USER]`)
        filter_row = ThemedFrame(section, secondary=True)
        filter_row.pack(fill=tk.X, pady=5)
        ThemedLabel(filter_row, text_key="select_user", font_size=12, bold=True).pack(side=tk.LEFT, padx=10)
        self.user_var = tk.StringVar(value="all")
        ThemedOptionMenu(
            filter_row,
            variable=self.user_var,
            values=["all"] + constants.BANDIT_USERS[1:],
        ).pack(side=tk.LEFT, padx=5)

        ThemedLabel(section, text_key="select_export_fields", font_size=14, bold=True).pack(anchor=tk.W, pady=5)

        checkbox_frame = ThemedFrame(section, secondary=True)
        checkbox_frame.pack(fill=tk.X, pady=5)

        self.field_vars = {}
        for i, field in enumerate(ALL_FIELDS):
            var = tk.BooleanVar(value=False)
            self.field_vars[field] = var
            cb = ThemedCheckbutton(checkbox_frame, text_key=field, variable=var)
            cb.grid(row=i // 4, column=i % 4, sticky=tk.W, padx=10, pady=5)

        button_frame = ThemedFrame(section, secondary=True)
        button_frame.pack(fill=tk.X, pady=10)
        ThemedButton(button_frame, text="all_fields", command=self.select_all_fields).pack(side=tk.LEFT, padx=5)
        ThemedButton(button_frame, text="clear_filter", command=self.clear_fields).pack(side=tk.LEFT, padx=5)

    def create_export_options(self, parent):
        options_frame = ThemedFrame(parent, secondary=True)
        options_frame.pack(fill=tk.X, padx=20, pady=20)

        ThemedLabel(options_frame, text_key="filename", font_size=12, bold=True).pack(anchor=tk.W, pady=5)

        filename_frame = ThemedFrame(options_frame, secondary=True)
        filename_frame.pack(fill=tk.X, pady=5)
        self.filename_entry = ThemedEntry(filename_frame)
        self.filename_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.filename_entry.insert(0, "export")

        button_frame = ThemedFrame(options_frame, secondary=True)
        button_frame.pack(fill=tk.X, pady=20)
        AccentButton(button_frame, text="export_to_pdf", command=self.export_pdf).pack(side=tk.LEFT, padx=5)
        ThemedButton(button_frame, text="export_to_excel", command=self.export_excel).pack(side=tk.LEFT, padx=5)
        ThemedButton(button_frame, text="export_to_json", command=self.export_json).pack(side=tk.LEFT, padx=5)
        ThemedButton(button_frame, text="export_to_csv", command=self.export_csv).pack(side=tk.LEFT, padx=5)
        ThemedButton(button_frame, text="export_to_markdown", command=self.export_markdown).pack(side=tk.LEFT, padx=5)

    def select_all_fields(self):
        for var in self.field_vars.values():
            var.set(True)

    def clear_fields(self):
        for var in self.field_vars.values():
            var.set(False)

    def get_selected_fields(self):
        return [field for field, var in self.field_vars.items() if var.get()]

    def _selected_users(self):
        selection = self.user_var.get()
        return [] if selection == "all" else [selection]

    def _export(self, **fmt):
        fields = self.get_selected_fields()
        filename = self.filename_entry.get().strip()

        if not fields:
            dialogs.warning(self, translator.get("warning"), translator.get("select_at_least_one"))
            return
        if not filename:
            dialogs.warning(self, translator.get("warning"), translator.get("invalid_input"))
            return

        try:
            export_utilities.export(
                fields,
                filename,
                users=self._selected_users(),
                **fmt,
            )
            dialogs.info(self, translator.get("success"), translator.get("export_success"))
        except Exception as e:
            dialogs.error(self, translator.get("error"), f"{translator.get('export_error')}: {str(e)}")

    def export_pdf(self):
        self._export(is_pdf=True)

    def export_excel(self):
        self._export(is_excel=True)

    def export_json(self):
        self._export(is_json=True)

    def export_csv(self):
        self._export(is_csv=True)

    def export_markdown(self):
        self._export(is_markdown=True)
