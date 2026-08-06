from main import (
    add_task,
    update_task,
    delete_task,
    list_tasks,
    list_tasks_by_tag
)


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
                add_task()

            elif choice == "2":
                update_task()

            elif choice == "3":
                delete_task()

            elif choice == "4":
                list_tasks()

            elif choice == "5":
                list_tasks_by_tag()

            elif choice == "6":
                print("Goodbye.")
                break

            else:
                print("Invalid option.")

        except Exception as error:
            print(f"[ERROR] {error}")


if __name__ == "__main__":
    menu()