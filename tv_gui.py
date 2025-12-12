"""
This module defines the graphical user interface (GUI) for the Television class
using the PyQt6 library.

The GUI provides buttons for:
- Power
- Channel Up / Down
- Volume Up / Down
- Mute
"""

from PyQt6.QtWidgets import (
    QWidget, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QMessageBox
)

from television import Television


class TelevisionGUI(QWidget):
    """
    A basic GUI interface to control a Television object.
    """

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Television Remote Control")

        # Create Television instance
        self.tv = Television()

        # Create label to show state
        self.label_display = QLabel(str(self.tv))

        # Create buttons
        self.btn_power = QPushButton("Power")
        self.btn_channel_up = QPushButton("Channel +")
        self.btn_channel_down = QPushButton("Channel -")
        self.btn_volume_up = QPushButton("Volume +")
        self.btn_volume_down = QPushButton("Volume -")
        self.btn_mute = QPushButton("Mute")

        # Connect buttons
        self.btn_power.clicked.connect(self.handle_power)
        self.btn_channel_up.clicked.connect(self.handle_channel_up)
        self.btn_channel_down.clicked.connect(self.handle_channel_down)
        self.btn_volume_up.clicked.connect(self.handle_volume_up)
        self.btn_volume_down.clicked.connect(self.handle_volume_down)
        self.btn_mute.clicked.connect(self.handle_mute)

        # Layouts
        main_layout = QVBoxLayout()
        row1 = QHBoxLayout()
        row2 = QHBoxLayout()
        row3 = QHBoxLayout()

        row1.addWidget(self.btn_power)
        row1.addWidget(self.btn_mute)

        row2.addWidget(self.btn_channel_down)
        row2.addWidget(self.btn_channel_up)

        row3.addWidget(self.btn_volume_down)
        row3.addWidget(self.btn_volume_up)

        main_layout.addWidget(self.label_display)
        main_layout.addLayout(row1)
        main_layout.addLayout(row2)
        main_layout.addLayout(row3)

        self.setLayout(main_layout)

    # -------- Helper method --------

    def update_display(self) -> None:
        """Update the display label to show the current state of the TV."""
        self.label_display.setText(str(self.tv))

    # -------- Button handlers (with basic exception handling) --------

    def handle_power(self) -> None:
        try:
            self.tv.power()
            self.update_display()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"An error occurred: {e}")

    def handle_channel_up(self) -> None:
        try:
            self.tv.channel_up()
            self.update_display()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"An error occurred: {e}")

    def handle_channel_down(self) -> None:
        try:
            self.tv.channel_down()
            self.update_display()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"An error occurred: {e}")

    def handle_volume_up(self) -> None:
        try:
            self.tv.volume_up()
            self.update_display()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"An error occurred: {e}")

    def handle_volume_down(self) -> None:
        try:
            self.tv.volume_down()
            self.update_display()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"An error occurred: {e}")

    def handle_mute(self) -> None:
        try:
            self.tv.mute()
            self.update_display()
        except Exception as e:
            QMessageBox.warning(self, "Error", f"An error occurred: {e}")
