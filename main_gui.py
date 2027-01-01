"""
OTW Bandit AutoPwn - GUI Application
Main entry point for the graphical user interface

Features:
- Modern GUI with CustomTkinter
- Theme support (light/dark mode), persisted across runs
- Multilingual (Spanish/English), persisted across runs
- All CLI features in GUI format

Usage:
    python main_gui.py
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import lib.constants as constants
import lib.local_utilities as local_utilities


def _ensure_dependencies():
    """Fail with a clear message instead of a raw ImportError."""
    try:
        import customtkinter  # noqa: F401
    except ImportError:
        print("[!] CustomTkinter is required for the GUI.")
        print("    Install dependencies with: pip install -r requirements.txt")
        sys.exit(1)


def main():
    """Main entry point for GUI"""
    _ensure_dependencies()

    # Make sure the data file exists (mirrors the CLI bootstrap in main.py)
    local_utilities.get_file_if_not_exists(
        constants.JSON_INFO_FILE, "utils", os.path.dirname(os.path.abspath(__file__))
    )

    from gui.main_window import MainWindow
    try:
        app = MainWindow()
        app.mainloop()
    except KeyboardInterrupt:
        print("\n[!] Application terminated by user")
        sys.exit(0)
    except Exception as e:
        print(f"[!] Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
