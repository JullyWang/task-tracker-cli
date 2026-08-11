from unittest.mock import patch
import pytest
from service import delete_task


class TestBehavior:
    def test_delete_task(self):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
                "createAt": "10/08/2026 10:00:00",
            },
            "2": {
                "description": "Learn pytest",
                "status": "todo",
                "createAt": "10/08/2026 11:00:00",
            },
        }

        with (
            patch("service.read_file", return_value=data),
            patch("service.write_file") as mock_write,
        ):
            delete_task("fake.json", "1")

        assert "1" not in data
        assert "2" in data

        mock_write.assert_called_once_with("fake.json", data)

    def test_delete_task_not_found(self):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
                "createAt": "10/08/2026 10:00:00",
            }
        }

        with (
            patch("service.read_file", return_value=data),
            patch("service.write_file") as mock_write,
        ):
            delete_task("fake.json", "999")

        assert "1" in data
        mock_write.assert_not_called()


class TestException:
    def test_delete_task_invalid_task_id(self):
        with pytest.raises(ValueError, match="Task id must be integer"):
            delete_task("fake.json", "abc")
