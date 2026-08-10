import json
import pytest
from service import add_task


class TestBehavior:
    def test_add_task_creates_task(self, tmp_path):
        # Arrange
        path = tmp_path / "tasks.json"
        path.write_text("{}")

        # Act
        add_task(path, "Learn Python", "todo")

        # Assert
        data = json.loads(path.read_text())

        assert "1" in data
        assert data["1"]["description"] == "Learn Python"
        assert data["1"]["status"] == "todo"
        assert "createAt" in data["1"]

    def test_add_task_strips_input(self, tmp_path):
        path = tmp_path / "tasks.json"
        path.write_text("{}")

        add_task(path, "  Learn Python  ", "  todo  ")

        data = json.loads(path.read_text())

        assert data["1"]["description"] == "Learn Python"
        assert data["1"]["status"] == "todo"

    def test_add_task_generates_next_id(self, tmp_path):
        path = tmp_path / "tasks.json"
        path.write_text(
            json.dumps(
                {
                    "1": {
                        "description": "Existing task",
                        "status": "todo",
                        "createAt": "01/01/2026 10:00:00",
                    },
                    "2": {
                        "description": "Another task",
                        "status": "done",
                        "createAt": "01/01/2026 11:00:00",
                    },
                }
            )
        )

        add_task(path, "New task", "todo")

        data = json.loads(path.read_text())

        assert "3" in data
        assert data["3"]["description"] == "New task"


class TestException:
    def test_add_task_rejects_invalid_status(self, tmp_path):
        path = tmp_path / "tasks.json"
        path.write_text("{}")

        with pytest.raises(ValueError, match="Invalid status"):
            add_task(path, "Learn Python", "invalid")
