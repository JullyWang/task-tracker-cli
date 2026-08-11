from pathlib import Path
import json


def ensure_file(path: Path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{}", encoding="utf-8")


def read_file(path: Path):
    try:
        with path.open() as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


def write_file(path: Path, data):
    with path.open("w") as f:
        json.dump(data, f, indent=4)
