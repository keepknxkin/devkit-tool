DevKit Tool

A lightweight Python command line toolkit designed to automate common developer tasks such as project creation, file organization, directory scanning, and system information display.

This project demonstrates modular Python design, basic automation, and CLI-based application structure.

---

Overview

DevKit Tool is a terminal-based utility that helps automate repetitive development tasks. It is structured to simulate real-world developer tools using a simple command interface.

The project is split into a main CLI file and a utility module to keep the code organized and maintainable.

---

Features

System Information
Displays details about the operating system, Python version, and machine information.

Directory Scanner
Lists all files and folders in the current working directory.

Project Generator
Creates a structured project folder with predefined directories.

File Organizer
Sorts files into categorized folders based on file type.

Search Tool
Searches for a keyword inside files in the current directory.

Time Utility
Displays the current system time.

---

Installation

Clone the repository

git clone https://github.com/YOUR_USERNAME/devkit-tool.git

cd devkit-tool

Ensure Python is installed

python --version

This project works with Python 3.8 and above.

---

Usage

Run commands using Python

Show system information

py devkit.py info

Scan current directory

py devkit.py scan

Create a new project structure

py devkit.py project myapp

Organize files in the current directory

py devkit.py clean

Search inside files

py devkit.py search keyword

Show current time

py devkit.py time

---

Project Structure

devkit.py
Main CLI entry point

tools.py
Utility functions and system operations

README.md
Project documentation

devkit_log.txt
Automatically generated log file during execution

---

How It Works

The tool uses a command based interface. The main file reads user input from the terminal and calls functions stored in a separate utility module.

This separation improves readability and makes the project easier to extend.

---

Future Improvements

Interactive command menu without arguments

Terminal UI enhancements

Plugin system for custom commands

Configuration file support

Improved error handling and logging system

---

Notes

Some commands may modify files or directories in the current working path. Use caution when running file organization or project generation features in important folders.

---

Purpose

This project was created as a learning exercise to understand how command line tools are structured and how Python can be used for file system automation and developer productivity tools.
