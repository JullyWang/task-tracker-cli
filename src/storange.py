from pathlib import Path
import json


def read_data(path: Path):
    try:
        with path.open() as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


def write_data(path: Path, data):
    with path.open("w") as f:
        json.dump(data, f, indent=4)