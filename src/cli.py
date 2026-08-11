from pathlib import Path
from storage import ensure_file
from service import add_task, update_task, delete_task, list_tasks, list_tasks_by_status

DB_FILE = Path("data/db.json")


def menu():
    # validate file existance
    ensure_file(DB_FILE)

    while True:
        print()
        print("===== TASK CLI =====")
        print("1. Add Task")
        print("2. Update Task")
        print("3. Delete Task")
        print("4. View Tasks")
        print("5. View Tasks by Status")
        print("6. Exit")

        choice = input("Choose: ")

        try:
            if choice == "1":
                description = input("Task name: ")
                status = input("Tag (done/in progress): ")

                add_task(DB_FILE, description, status)

                print("Task added.")

            elif choice == "2":
                task_id = input("Task id: ")
                field = input("Field to update (description/status): ")
                new_value = input("New value: ")

                update_task(DB_FILE, task_id, field, new_value)

                print("Task updated.")

            elif choice == "3":
                task_id = input("Task id: ")

                delete_task(DB_FILE, task_id)

            elif choice == "4":
                list_tasks(DB_FILE)

            elif choice == "5":
                choose_status = input("Choose status (done/in progress): ")

                list_tasks_by_status(DB_FILE, choose_status)

            elif choice == "6":
                print("Goodbye.")
                break

            else:
                print("Invalid option.")

        except Exception as error:
            print(f"[ERROR] {error}")


if __name__ == "__main__":
    menu()
