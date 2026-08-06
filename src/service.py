from storage import read_data, write_data


VALID_TAGS = {
    "done",
    "not done",
    "in progress",
}

def add_task(path, task_name, tag):
    name = task_name.strip()
    tag = tag.strip()

    if tag not in VALID_TAGS:
        print("[DEBUG] Invalid tag.")
        raise ValueError("Invalid tag")

    data = read_data(path)

    if name in data:
        print("[DEBUG] Task existed.")
        return
    else:
        data[name] = {
            "tag": tag
        }

    write_data(path, data)

    print("Task added.")


def update_task(path, task_name, field):
    name = task_name.strip()

    data = read_data(path)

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

    write_data(path, data)

    print("Task updated.")


def delete_task(path, task_name):
    
    name = task_name.strip()

    data = read_data(path)

    if name in data:
        del data[name]
        write_data(path, data)
        print(f"Deleted task {data[name]}")
    else:
        print("[DEBUG] Task not found.")


def list_tasks(path):
    data = read_data(path)

    if not data:
        print("No task.")


    for k, v in data.items():
        print(
            f'Task Name: {k} | Tag: {data[k]["tag"]}'
        )
        


def list_tasks_by_tag(path, choose_tag):
    
    tag = choose_tag.strip()

    if tag not in VALID_TAGS:
            print("[DEBUG] Invalid tag.")
            raise ValueError("Invalid tag")

    data = read_data(path)

    if not data:
        print("No task.")
        return

    for k, v in data.items():
        if data[k]['tag'] == tag:
            print(f'Task Name: {k} ')

    
