from datetime import datetime
from storage import read_file, write_file


VALID_STATUS = {"done", "todo", "in progress"}


def add_task(path, description, status):
    # usr input
    description = description.strip()
    status = status.strip()

    # validate input
    if status not in VALID_STATUS:
        raise ValueError("Invalid status")

    # read data
    data = read_file(path)

    # calculate task_id
    task_id = max(map(int, data.keys()), default=0) + 1

    # add task
    data[task_id] = {
        "description": description,
        "status": status,
        "createAt": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
    }

    # write json
    write_file(path, data)


def update_task(path, task_id, field, new_value):
    # usr input
    task_id = task_id
    field = field.strip()

    # read data
    data = read_file(path)

    # validate task_id input
    if task_id not in data:
        print("[DEBUG] Task not found.")
        raise AttributeError("Id not found.")

    # validate field input
    if field not in data[task_id].keys():
        print("[DEBUG] Invalid field.")
        raise ValueError("Invalid field")

    # validate new_value input
    if field == "status":
        if new_value not in VALID_STATUS:
            print("[DEBUG] Invalid status.")
            raise ValueError("Invalid status")
    elif field == "description":
        if not isinstance(new_value, str):
            print("[DEBUG] Invalid description.")
            raise TypeError("Invalid description")
    elif field == "createAt":
        print("[DEBUG] Cannot edit meta data.")
        raise AttributeError("Invalid field")

    value = new_value.strip()

    data[str(task_id)][field] = value
    data[str(task_id)]["updateAt"] = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    write_file(path, data)


def delete_task(path, task_id):
    # search by task id
    if not task_id.isdigit():
        raise ValueError("Task id must be integer.")

    # read data
    data = read_file(path)

    if task_id not in data:
        print("[DEBUG] Task not found.")
        return

    description = data[task_id]["description"]
    del data[task_id]
    write_file(path, data)

    print(f"Deleted task {task_id}: {description}")


def list_tasks(path):
    # read data
    data = read_file(path)

    if not data:
        print("No task.")
        return

    for k, v in data.items():
        if "updateAt" not in data[k]:
            print(
                f"Task ID: {k} | Description: {data[k]['description']}"
                f" | Status: {data[k]['status']}"
                f" | Create At: {data[k]['createAt']}"
            )
        else:
            print(
                f"Task ID: {k} | Description: {data[k]['description']}"
                f" | Status: {data[k]['status']}"
                f" | Create At: {data[k]['createAt']}"
                f" | Update At: {data[k]['updateAt']}"
            )


def list_tasks_by_status(path, choose_status):
    status = choose_status.strip()

    if status not in VALID_STATUS:
        print("[DEBUG] Invalid status.")
        raise ValueError("Invalid status")

    data = read_file(path)

    if not data:
        print("No task.")
        return

    for k, v in data.items():
        if status in data[k]["status"]:
            print(f"Task Name: {data[k]['description']} ")
        else:
            print(f"No task with status: {status} was found.")
