from src.main import ensure_file, read_data, add_task
import os

class TestFile:
    def test_ensure_file(self):
        FILE_NAME = "/Users/jessehoang/Documents/my_project/task_tracker/data/db.json"
        is_exists = ensure_file()
        if os.path.exists(FILE_NAME):
            assert "File existed."
        else:
            assert "Created file."

    def test_read_data(self):
        data = read_data()
        if ensure_file == "Created file.":
            assert data == {}
        else:
            assert data == read_data()



