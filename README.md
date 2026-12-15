# CLI Task Manager

## Description

A command-line task management application developed
as the capstone project (Task 04) of the Python
Programming Internship at UpStartInterns.

## Features

- Add tasks with due dates.
- List all saved tasks.
- Filter tasks by status.
- Filter tasks by due date.
- Mark tasks as completed.
- Delete tasks.
- Persistent JSON storage.
- Date validation.
- Command-line subcommands using argparse.
- Six automated tests using pytest.

## Technologies Used

- Python 3
- argparse
- JSON
- pathlib
- datetime
- pytest
- setuptools

## Installation

Clone or download this repository and open the
project folder in a terminal.

Create a virtual environment:

    python -m venv .venv

On Windows, activate it using:

    .venv\Scripts\activate

On Linux or macOS:

    source .venv/bin/activate

Install the application and testing dependencies:

    python -m pip install -e ".[dev]"

## Usage

Display available commands:

    taskmanager --help

Add a task:

    taskmanager add "Study Python" --due 2026-12-20

List all tasks:

    taskmanager list

Filter pending tasks:

    taskmanager list --status pending

Filter completed tasks:

    taskmanager list --status completed

Filter by due date:

    taskmanager list --due 2026-12-20

Complete a task:

    taskmanager complete 1

Delete a task:

    taskmanager delete 1

## Running Tests

    python -m pytest -v

The project includes six automated tests covering
task creation, status filtering, due date filtering,
task completion, deletion and date validation.

## Design Decisions

- argparse subcommands are used instead of a menu loop.
- Tasks are stored as dictionaries in a JSON file.
- Task data is saved in the user's home directory.
- Each task has a numeric ID.
- Tasks have pending or completed status.
- Dates use the YYYY-MM-DD format.
- Due date filtering matches an exact date.
- Tests use temporary files to protect saved tasks.

## Author

Cheekati Siddhartha

## Internship

UpStartInterns - Python Programming

Task 04 - Capstone: CLI Task Manager