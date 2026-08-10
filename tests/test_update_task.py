from unittest.mock import patch
import pytest
from service import update_task


class TestBehavior:
    def test_update_task_description(self):
        data = {
            "1": {
            "description": "Old description",
            "status": "todo",
            "createAt": "10/08/2026 10:00:00",
            }
        }

        with patch("service.read_file", return_value=data), \
            patch("service.write_file"):

            update_task("fake.json", "1", "description", "New Description")

        assert data["1"]["description"] == "New Description"

    def test_update_task_status(self):
        data = {
        "1": {
            "description": "Learn Python",
            "status": "todo",
            "createAt": "10/08/2026 10:00:00",
        }
    }

        with patch("service.read_file", return_value=data), \
            patch("service.write_file"):

            update_task("fake.json", "1", "status", "done")

        assert data["1"]["status"] == "done"


class TestException:
    def test_update_task_invalid_task_id(self):
        data = {
        "1": {
            "description": "Learn Python",
            "status": "todo",
            "createAt": "10/08/2026 10:00:00",
        }
    }

        with patch("service.read_file", return_value=data), \
            patch("service.write_file"):

            with pytest.raises(AttributeError, match="Id not found"):
                update_task("fake.json", "999", "description", "New description")

    def test_update_task_invalid_field(self):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
                "createAt": "10/08/2026 10:00:00",
            }
        }

        with patch("service.read_file", return_value=data), \
            patch("service.write_file"):

            with pytest.raises(ValueError, match="Invalid field"):
                update_task("fake.json", "1", "invalid_field", "something")

    def test_update_task_invalid_status(self):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
                "createAt": "10/08/2026 10:00:00",
            }
        }

        with patch("service.read_file", return_value=data), \
            patch("service.write_file"):

            with pytest.raises(ValueError, match="Invalid status"):
                update_task("fake.json", "1", "status", "invalid_status")

    def test_update_task_invalid_description(self):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
                "createAt": "10/08/2026 10:00:00",
            }
        }

        with patch("service.read_file", return_value=data), \
            patch("service.write_file"):

            with pytest.raises(TypeError, match="Invalid description"):
                update_task("fake.json", "1", "description", 123)

    def test_update_task_cannot_update_create_at(self):
        data = {
            "1": {
                "description": "Learn Python",
                "status": "todo",
                "createAt": "10/08/2026 10:00:00",
            }
        }

        with patch("service.read_file", return_value=data), \
            patch("service.write_file"):

            with pytest.raises(AttributeError, match="Invalid field"):
                update_task("fake.json", "1", "createAt", "11/08/2026 10:00:00")