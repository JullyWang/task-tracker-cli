from unittest.mock import patch
from service import list_tasks


def test_list_tasks_with_update_at(capsys):
    data = {
        "1": {
            "description": "Learn Python",
            "status": "done",
            "createAt": "10/08/2026 10:00:00",
            "updateAt": "11/08/2026 09:00:00",
        }
    }

    with patch("service.read_file", return_value=data):
        list_tasks("fake.json")

    captured = capsys.readouterr()

    assert (
        "Task ID: 1 | Description: Learn Python"
        " | Status: done | Create At: 10/08/2026 10:00:00"
        " | Update At: 11/08/2026 09:00:00"
    ) in captured.out


def test_list_tasks_without_update_at(capsys):
    data = {
        "1": {
            "description": "Learn Python",
            "status": "study",
            "createAt": "10/08/2026 10:00:00",
            "updateAt": "",
        }
    }

    with patch("service.read_file", return_value=data):
        list_tasks("fake.json")

    captured = capsys.readouterr()

    assert (
        "Task ID: 1 | Description: Learn Python"
        " | Status: study | Create At: 10/08/2026 10:00:00"
    ) in captured.out

    assert "Update At:" not in captured.out


def test_list_tasks_empty(capsys):
    with patch("service.read_file", return_value={}):
        list_tasks("fake.json")

    captured = capsys.readouterr()

    assert captured.out.strip() == "No task."
