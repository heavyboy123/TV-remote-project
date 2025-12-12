"""
main.py
Entry point for the Television PyQt6 application.
"""

import sys
from PyQt6.QtWidgets import QApplication
from tv_gui import TelevisionGUI


def main() -> None:
    """Start the PyQt application and display the GUI window."""
    app = QApplication(sys.argv)
    window = TelevisionGUI()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
