# Task Tracker CLI

## What is this?

Task Tracker is a simple command-line application for tracking and managing tasks.

The project provides a CLI for creating, updating, deleting, and listing tasks, with task data persisted in a local JSON file.

## Features

* Add, update, and delete tasks.
* Mark tasks as `in-progress` or `done`.
* List all tasks.
* List tasks by tag/status.
* Use `argparse` to parse command-line arguments.
* Persist task data in a JSON file.
* Use `pathlib` for file and path handling.

## Installation

Clone the repository and install the project in editable mode:

```bash
git clone https://github.com/JullyWang/task-tracker.git
cd task-tracker
pip install -e .
```

After installation, the `task` command is available from the terminal.

## Usage

### Add a task

```bash
task-cli add "Buy groceries" "todo"
```

### Update a task

Mark a task as in-progress:

```bash
task-cli update 1 --status in-progress
```

Mark a task as done:

```bash
task-cli update 1 status done
```

### List all tasks

```bash
task-cli list
```

Example output:

```text
Task ID: 1 | Description: Buy groceries | Status: done | Create At: 17/08/2026 15:37:44
```

### List tasks by status

```bash
task-cli list-by-status in-progress
```

### Delete a task

```bash
task-cli delete 1
```


## Testing

The project uses `pytest` for automated testing.

Run the test suite with:

```bash
pytest
```

The tests cover the application logic and CLI behavior, including:

* Task creation, updating, and deletion.
* Task listing and filtering.
* Argument parsing.
* CLI command dispatch.
* Edge cases and invalid inputs.

## Design

The project's architecture and design decisions are documented separately in [`design.md`](design.md).

This includes:

* Project structure.
* Module responsibilities.
* Data flow.
* Data model.
* Design decisions and trade-offs.

## What I Learned

This project was built to practice more than just Python syntax. Key areas of learning include:

* Separating application responsibilities into different modules.
* Designing code that is easier to test.
* Writing tests with `pytest`.
* Using `argparse` to build a CLI.
* Managing project configuration with `pyproject.toml`.
* Installing a local project in editable mode.
* Working with Git branches, commits, and pre-commit hooks.
* Thinking about project structure and maintainability.

## Status

This is a learning project focused on practicing Python project structure, testing, CLI development, and software engineering workflow.
