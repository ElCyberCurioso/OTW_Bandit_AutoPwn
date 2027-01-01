"""
List view for displaying user information.
"""

import tkinter as tk
import threading
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from gui.widgets import (
    ThemedFrame, ThemedLabel, ThemedButton, AccentButton,
    ThemedCheckbutton, ThemedTreeview, ThemedScrollbar, ThemedOptionMenu,
    ThemedEntry,
)
from gui.translations import translator
from gui import dialogs
import lib.constants as constants
import lib.data_utilities as data_utilities
import lib.exploitation_chain as ec

ALL_FIELDS = ["user", "password", "details", "tags", "url", "sshkey", "temp_folder", "notes"]


class ListView(ThemedFrame):
    """List/Display view"""

    def __init__(self, parent):
        super().__init__(parent)
        self.selected_fields = ["user", "password", "temp_folder", "notes"]
        self._all_rows = []        # cached row value-lists for the current columns (F7 filter source)
        self._verifying = False
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        title_frame = ThemedFrame(self)
        title_frame.pack(fill=tk.X, padx=30, pady=20)
        ThemedLabel(title_frame, text_key="list_info", font_size=24, bold=True).pack(anchor=tk.W)

        self.create_field_selection()
        self.create_table()
        self.create_action_buttons()

    def create_field_selection(self):
        section = ThemedFrame(self, secondary=True)
        section.pack(fill=tk.X, padx=30, pady=10)

        # User filter (CLI parity with `list [USER]`)
        filter_row = ThemedFrame(section, secondary=True)
        filter_row.pack(fill=tk.X, pady=5)
        ThemedLabel(filter_row, text_key="select_user", font_size=12, bold=True).pack(side=tk.LEFT, padx=10)
        self.user_var = tk.StringVar(value="all")
        ThemedOptionMenu(
            filter_row,
            variable=self.user_var,
            values=["all"] + constants.BANDIT_USERS[1:],
            command=lambda _=None: self.load_data(),
        ).pack(side=tk.LEFT, padx=5)

        # Free-text search across the shown columns (F7)
        ThemedLabel(filter_row, text_key="search", font_size=12, bold=True).pack(side=tk.LEFT, padx=(20, 10))
        self.search_entry = ThemedEntry(filter_row)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.search_entry.bind("<KeyRelease>", lambda _e=None: self._populate())

        ThemedLabel(section, text_key="select_fields", font_size=12, bold=True).pack(anchor=tk.W, pady=5)

        checkbox_frame = ThemedFrame(section, secondary=True)
        checkbox_frame.pack(fill=tk.X, pady=5)

        self.field_vars = {}
        for i, field in enumerate(ALL_FIELDS):
            var = tk.BooleanVar(value=field in self.selected_fields)
            self.field_vars[field] = var
            cb = ThemedCheckbutton(
                checkbox_frame,
                text_key=field,
                variable=var,
                command=self.update_fields,
            )
            cb.grid(row=i // 4, column=i % 4, sticky=tk.W, padx=10, pady=5)

    def create_table(self):
        self.table_frame = ThemedFrame(self)
        self.table_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=10)
        self._build_tree()

    def _build_tree(self):
        v_scrollbar = ThemedScrollbar(self.table_frame)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        h_scrollbar = ThemedScrollbar(self.table_frame, orient=tk.HORIZONTAL)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)

        self.tree = ThemedTreeview(
            self.table_frame,
            columns=self.selected_fields,
            yscrollcommand=v_scrollbar.set,
            xscrollcommand=h_scrollbar.set,
        )
        self.tree.pack(fill=tk.BOTH, expand=True)

        v_scrollbar.configure(command=self.tree.yview)
        h_scrollbar.configure(command=self.tree.xview)

        # Right-click a cell to copy its value (F6)
        self.tree.bind("<Button-3>", self._on_right_click)

    def create_action_buttons(self):
        button_frame = ThemedFrame(self)
        button_frame.pack(fill=tk.X, padx=30, pady=10)
        AccentButton(button_frame, text="refresh", command=self.load_data).pack(side=tk.LEFT, padx=5)
        self.verify_btn = ThemedButton(button_frame, text="verify_creds", command=self.verify_selected)
        self.verify_btn.pack(side=tk.LEFT, padx=5)
        ThemedButton(button_frame, text="clear_filter", command=self.clear_selection).pack(side=tk.LEFT, padx=5)

    def update_fields(self):
        self.selected_fields = [field for field, var in self.field_vars.items() if var.get()]
        if not self.selected_fields:
            dialogs.warning(self, translator.get("warning"), translator.get("select_at_least_one"))
            self.field_vars["user"].set(True)
            self.selected_fields = ["user"]
        self.refresh_table()

    def refresh_table(self):
        for widget in self.table_frame.winfo_children():
            widget.destroy()
        self._build_tree()
        self.load_data()

    def load_data(self):
        try:
            selection = self.user_var.get()
            users = [] if selection == "all" else [selection]

            df = data_utilities.get_custom_data_json(
                users=users,
                as_list=False,
                is_print=False,
                fields=self.selected_fields,
            )

            self._all_rows = []
            if df is not None and len(df) > 0:
                for _, row in df.iterrows():
                    self._all_rows.append(
                        [str(row[col]) if row[col] else "" for col in self.selected_fields]
                    )

            for col in self.selected_fields:
                col_name = translator.get(col) if col in ALL_FIELDS else col
                self.tree.heading(col, text=col_name)
                self.tree.column(col, width=150, anchor=tk.W)

            self._populate()
        except Exception as e:
            dialogs.error(self, translator.get("error"), f"Error loading data: {str(e)}")

    def _populate(self):
        """Refill the tree from the cache, applying the free-text filter (F7)."""
        try:
            for item in self.tree.get_children():
                self.tree.delete(item)
            query = ""
            if hasattr(self, "search_entry"):
                try:
                    query = self.search_entry.get().strip().lower()
                except tk.TclError:
                    query = ""
            for values in self._all_rows:
                if query and not any(query in v.lower() for v in values):
                    continue
                self.tree.insert("", tk.END, values=values)
        except tk.TclError:
            pass

    # ---- copy (F6) -------------------------------------------------------
    def _on_right_click(self, event):
        row = self.tree.identify_row(event.y)
        col = self.tree.identify_column(event.x)  # "#N"
        if not row or not col:
            return
        try:
            idx = int(col.replace("#", "")) - 1
        except ValueError:
            return
        if idx < 0 or idx >= len(self.selected_fields):
            return
        values = self.tree.item(row, "values")
        if idx >= len(values):
            return
        value = values[idx]
        field = self.selected_fields[idx]
        col_name = translator.get(field) if field in ALL_FIELDS else field

        menu = tk.Menu(self, tearoff=0)
        menu.add_command(
            label=f"{translator.get('copy')} ({col_name})",
            command=lambda v=value: self._copy(v),
        )
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _copy(self, value):
        try:
            self.clipboard_clear()
            self.clipboard_append(value)
        except tk.TclError:
            pass

    # ---- verify credentials (F4) ----------------------------------------
    def verify_selected(self):
        if self._verifying:
            return
        selection = self.user_var.get()
        if selection == "all":
            dialogs.info(self, translator.get("info"), translator.get("select_user_to_verify"))
            return

        self._verifying = True
        try:
            self.verify_btn.configure(state="disabled")
        except tk.TclError:
            pass
        threading.Thread(target=self._run_verify, args=(selection,), daemon=True).start()

    def _run_verify(self, user):
        ok, err = None, None
        try:
            ok = ec.verify_credentials(user)
        except Exception as e:
            err = str(e)
        try:
            self.after(0, lambda: self._verify_done(user, ok, err))
        except (tk.TclError, RuntimeError):
            self._verifying = False

    def _verify_done(self, user, ok, err):
        self._verifying = False
        try:
            if self.verify_btn.winfo_exists():
                self.verify_btn.configure(state="normal")
        except tk.TclError:
            pass
        if err is not None:
            dialogs.error(self, translator.get("error"), err)
        elif ok:
            dialogs.info(self, translator.get("success"), translator.get("creds_valid", user=user))
        else:
            dialogs.warning(self, translator.get("warning"), translator.get("creds_invalid", user=user))

    def clear_selection(self):
        for var in self.field_vars.values():
            var.set(False)
        self.field_vars["user"].set(True)
        self.field_vars["password"].set(True)
        self.update_fields()
