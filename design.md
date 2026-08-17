# Design

## 1. Overview

Task Tracker is a simple command-line application for managing tasks, designed to demonstrate software design, testing, and CLI development practices.

## 2. Architecture

The application is separated into layers based on responsibility:

```text
User
  │
  ▼
CLI / argparse
  │
  ▼
Service
  │
  ▼
Storage
  │
  ▼
data/db.json
```

### Responsibilities

* **CLI / argparse** — Parse command-line arguments, dispatch commands, and handle CLI-level input validation.
* **Service** — Handle business logic and task operations.
* **Storage** — Handle reading and writing task data.
* **Data** — Persist task data in a local JSON file.

The CLI layer does not contain business logic. The service layer is independent of the CLI implementation, allowing the business logic to be tested separately.

## 3. Data Model

Tasks are stored in a JSON object where each task ID is used as the key, and the corresponding value contains the task data.

```json
{
    "1": {
        "description": "Add argparse",
        "status": "in-progress",
        "createAt": "17/08/2026 15:37:44",
        "updateAt": "17/08/2026 15:40:06"
    },
    "2": {
        "description": "Buy groceries",
        "status": "todo",
        "createAt": "17/08/2026 15:39:15"
    }
}
```

Using the task ID as the key allows a task to be accessed directly:

```python
data[task_id][field]
```

This structure provides approximately **O(1)** average-time lookup by task ID, making it more efficient than searching through a collection of task objects sequentially.

The task ID therefore serves both as the unique identifier of a task and as the key used to access its stored data.

## 4. CLI Design

<!-- TODO -->

## 5. Error Handling & Validation

<!-- TODO -->

## 6. Testing Strategy

<!-- TODO -->

## 7. Project Structure

task-tracker/
├── README.md
├── data
│   └── db.json
├── design.md
├── pyproject.toml
├── src
│   ├── argparse_cli.py
│   ├── cli.py
│   ├── service.py
│   └── storage.py
└── tests
    ├── test_add_task.py
    ├── test_build_parser.py
    ├── test_delete_task.py
    ├── test_list_tasks.py
    ├── test_list_tasks_by_status.py
    ├── test_main_dispatch_cli.py
    ├── test_storage.py
    └── test_update_task.py

## 8. Design Decisions

<!-- TODO -->

## Project Structure

task-tracker/
│
├── src/       
│   ├── service.py      
│   ├── storage.py    
    └── cli.py
│
├── data/
│   └── db.json
│
└── tests/
    ├── test_service.py
    └── test_storage.py

## Data Structure


## Taks Properties

- `id`: A unique identifier for the task
- `description`: A short description of the task
- `status`: The status of the task (todo, in-progress, done)
- `createdAt`: The date and time when the task was created
- `updatedAt`: The date and time when the task was last updated

