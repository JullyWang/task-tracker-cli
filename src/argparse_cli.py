import argparse
from pathlib import Path
from storage import ensure_file
from service import (
    add_task,
    update_task,
    delete_task,
    list_tasks,
    list_tasks_by_status,
)

DB_FILE = Path("data/db.json")


def build_parser():
    parser = argparse.ArgumentParser(description="Task management CLI")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    add_parser = subparsers.add_parser(
        "add",
        help="Add new task",
    )
    add_parser.add_argument(
        "description",
        help="Task description",
    )
    add_parser.add_argument(
        "status",
        choices=["done", "in progress", "todo"],
        help="Task status",
    )

    # update
    update_parser = subparsers.add_parser(
        "update",
        help="Update a task",
    )
    update_parser.add_argument(
        "task_id",
        help="Task ID",
    )
    update_parser.add_argument(
        "field",
        choices=["description", "status"],
        help="Field to update",
    )
    update_parser.add_argument("value", help="New value")

    # delete
    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete a task",
    )
    delete_parser.add_argument(
        "task_id",
        help="Task ID",
    )

    # list
    subparsers.add_parser(
        "list",
        help="View all tasks",
    )

    # list-by-status
    status_parser = subparsers.add_parser(
        "list-by-status",
        help="View tasks by status",
    )
    status_parser.add_argument(
        "status",
        choices=["todo", "done", "in progress"],
        help="Tasks status",
    )

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    ensure_file(DB_FILE)

    try:
        if args.command == "add":
            add_task(
                DB_FILE,
                args.description,
                args.status,
            )
            print("Task added.")

        elif args.command == "update":
            update_task(DB_FILE, args.task_id, args.field, args.value)

            print("Task updated.")

        elif args.command == "delete":
            delete_task(
                DB_FILE,
                args.task_id,
            )

        elif args.command == "list":
            list_tasks(DB_FILE)

        elif args.command == "list-by-status":
            list_tasks_by_status(
                DB_FILE,
                args.status,
            )

    except Exception as error:
        print(f"[ERROR] {error}")


if __name__ == "__main__":
    main()
