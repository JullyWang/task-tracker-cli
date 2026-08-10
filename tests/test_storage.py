from storage import read_file, write_file, ensure_file

class TestReadData:
    def test_read_data(self, tmp_path):
        db = tmp_path / "db.json"
        db.write_text("{}")
        data = read_file(db)

        assert data == {}

class TestWriteData:
    def test_write_data_exists(self, tmp_path):
        db = tmp_path / "db.json"
        data = {
        "1": {
            "description": "Learn Python",
            "status": "in progress",
            "createAt": "09/08/2026 17:42:31"
        }
    }
        write_file(db, data)

        assert db.exists()

    def test_write_file(self, tmp_path):
        db = tmp_path / "db.json"

        data = {
            "task1": {
                "task_name": "Learn Python",
                "tag": "done"
            }
        }

        write_file(db, data)

        assert read_file(db) == data

class TestEnsureFile:
    def test_file_create_file(self, tmp_path):
        db = tmp_path / "db.json"

        ensure_file(db)

        assert db.exists()

    def test_create_empty_json(self, tmp_path):
        db = tmp_path / "db.json"

        ensure_file(db)

        assert read_file(db) == {}

    def test_file_does_not_override_existing_file(self, tmp_path):
        db = tmp_path / "db.json"

        db.write_text("""
    {
        "task1": {
            "task_name": "Learn Python",
            "tag": "done"
        }
    }
    """)

        ensure_file(db)

        assert read_file(db) == {
        "task1": {
            "task_name": "Learn Python",
            "tag": "done"
        }
    }

