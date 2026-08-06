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


