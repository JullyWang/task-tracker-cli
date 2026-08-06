from pathlib import Path
from service import (
    add_task,
    update_task,
    delete_task,
    list_tasks,
    list_tasks_by_tag
)

DB_FILE = Path("data/db.json")

def menu():
    while True:
        print()
        print("===== TASK CLI =====")
        print("1. Add Task")
        print("2. Update Task")
        print("3. Delete Task")
        print("4. View Tasks")
        print("5. View Tasks by Tag")
        print("6. Exit")

        choice = input("Choose: ")

        try:
            if choice == "1":
                name = input("Task name: ")
                tag = input("Tag (done/not done/in progress): ")
 
                data = read_data()

                add_task(DB_FILE, name, tag)

            elif choice == "2":
                task_name = input("Task name: ")
                field = input("Field to update (name/tag): ")

                update_task(DB_FILE, task_name)

            elif choice == "3":
                task_name = input("Task name: ")

                delete_task(DB_FILE, task_name)

            elif choice == "4":
                list_tasks(DB_FILE)

            elif choice == "5":
                choose_tag = input("Choose tag (done/not done/in progress): ")

                list_tasks_by_tag(DB_FILE, choose_tag)

            elif choice == "6":
                print("Goodbye.")
                break

            else:
                print("Invalid option.")

        except Exception as error:
            print(f"[ERROR] {error}")


if __name__ == "__main__":
    menu()