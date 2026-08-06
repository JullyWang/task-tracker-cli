import json
import os

FILE_NAME = "data/db.json"
VALID_TAGS = ["done", "not done", "in progress"]


def ensure_file():
    if os.path.exists(FILE_NAME):
        return ("File existed.")
    else:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump({}, file, indent=4)
            return ("Created file.")


def read_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return {}


def write_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def add_task(task_name, tag):
    name = task_name.strip()
    tag = tag.strip()

    if tag not in VALID_TAGS:
        print("[DEBUG] Invalid tag.")
        raise ValueError("Invalid tag")

    data = read_data()

    if name in data:
        print("[DEBUG] Task existed.")
        return
    else:
        data[name] = {
            "tag": tag
        }

    write_data(data)

    print("Task added.")


def update_task(task_name, field):
    name = task_name.strip()

    data = read_data()

    if name not in data:
        print("[DEBUG] Task not found.")
        return

    field = field.strip()

    if field not in ["name", "tag"]:
        print("[DEBUG] Invalid field.")
        raise ValueError("Invalid field")

    new_value = input("New value: ")

    if not isinstance(new_value, str):
        print("[DEBUG] Input must be string.")
        raise TypeError("Input must be string")

    if field == "tag":
        if new_value not in VALID_TAGS:
            print("[DEBUG] Invalid tag.")
            raise ValueError("Invalid tag")

    data[task_name][field] = new_value

    write_data(data)

    print("Task updated.")


def delete_task(task_name):
    
    name = task_name.strip()

    data = read_data()

    if name in data:
        del data[name]
        write_data(data)
        print(f"Deleted task {data[name]}")
    else:
        print("[DEBUG] Task not found.")


def list_tasks():
    data = read_data()

    if not data:
        print("No task.")


    for k, v in data.items():
        print(
            f'Task Name: {k} | Tag: {data[k]["tag"]}'
        )
        


def list_tasks_by_tag(choose_tag):
    
    tag = choose_tag.strip()

    if tag not in VALID_TAGS:
            print("[DEBUG] Invalid tag.")
            raise ValueError("Invalid tag")

    data = read_data()

    if not data:
        print("No task.")
        return

    for k, v in data.items():
        if data[k]['tag'] == tag:
            print(f'Task Name: {k} ')

    
