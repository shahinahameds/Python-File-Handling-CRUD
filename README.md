# File Handling CRUD Operations

A command-line Python project for performing **Create, Read, Update, and Delete (CRUD)** operations on files using `pathlib` and `os`, complete with `try`/`except` error handling.

## Features
- **Create File (`1`)** — Checks if the file already exists, then creates a new file and writes user input into it.
- **Read File (`2`)** — Opens an existing file and displays its contents in the terminal.
- **Update File (`3`)** — Supports three update modes:
  1. Rename the file (with duplicate-name check)
  2. Append new data to the file
  3. Overwrite the file contents
  4. Safely verifies that the file exists before deleting it using `os.remove()`.

## Tech Stack
- **Python 3**
- Built-in modules: `pathlib`, `os`

## How to Run
```bash
python "File Handling CRUD Operations.py"

press 1 to create file:
press 2 to read file:
press 3 to update file:
press 4 to delete file:
Enter your choice:
