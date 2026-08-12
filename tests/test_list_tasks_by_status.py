from unittest.mock import patch
import pytest
from service import list_tasks_by_status


class TestBehavior:
    def test_list_tasks_by_status(self, capsys):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
            },
            "2": {
                "description": "Learn pytest",
                "status": "done",
            },
            "3": {
                "description": "Build project",
                "status": "todo",
            },
        }

        with patch("service.read_file", return_value=data):
            list_tasks_by_status("fake.json", "todo")

        captured = capsys.readouterr()

        assert "Task Name: Learn Python" in captured.out
        assert "Task Name: Build project" in captured.out
        assert "Task Name: Learn pytest" not in captured.out

    def test_list_tasks_by_status_strips_input(self, capsys):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
            },
            "2": {
                "description": "Learn pytest",
                "status": "done",
            },
        }

        with patch("service.read_file", return_value=data):
            list_tasks_by_status("fake.json", "  todo ")

        captured = capsys.readouterr()

        assert "Task Name: Learn Python" in captured.out

    def test_list_tasks_by_status_no_matching_status(self, capsys):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
            }
        }

        with patch("service.read_file", return_value=data):
            list_tasks_by_status("fake.json", "done")

        captured = capsys.readouterr()

        assert captured.out == "No task with status: done was found.\n"


class TestException:
    def test_list_tasks_by_status_invalid_status(self):
        with pytest.raises(ValueError, match="Invalid status"):
            list_tasks_by_status("fake.json", "invalid")
