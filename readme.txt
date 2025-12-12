Television Controller Application

Overview:

This project is an improved version of Lab 12. The application simulates a simple television that the user can control using a graphical user interface (GUI) built with PyQt6.


The program supports:

Turning the TV on and off

Changing channels (with wrap-around)

Changing volume (with limits)

Muting and unmuting


This project demonstrates the use of:

Object-Oriented Programming

PyQt6 GUI programming

Code organization and modules

Data hiding and encapsulation

Exception handling

Docstrings and type hints

Unit testing with pytest


Features:

Power toggle

Channel up and down with wrap-around

Volume up and down with limits

Mute and unmute

Real-time display of TV status

Simple error handling to avoid crashes

Unit tests for validation


Project Structure

Files included in this project:

television.py -> TV class and behavior
tv_gui.py -> PyQt6 GUI interface
main.py -> Entry point
test_television.py -> Pytest file

television.py contains the logic for simulating a TV.
tv_gui.py creates the GUI window and connects buttons to the TV methods.
main.py runs the application.
test_television.py contains a small test suite.

Requirements

Python 3.10 or later (tested on Python 3.11)
PyQt6
pytest (only needed for testing)

Installation

Download or clone this project.

Open the folder in PyCharm.

Install PyQt6 by running:

pip install PyQt6

pip install pytest

How to Run

Run the program by launching:

main.py

A window titled "Television Remote Control" will appear.
Use the buttons to control the TV.
The current status is displayed on the screen.

Running Unit Tests

If pytest is installed, run:

pytest test_television.py -v

All tests should pass.

How the Program Works

The GUI creates a Television object and calls its methods when buttons are pressed.

The Television class manages:

Power

Channel

Volume

Mute

The screen is updated using the str method that returns a string containing the current state.

Error Handling

Basic try/except is used in GUI functions to prevent the program from crashing.


