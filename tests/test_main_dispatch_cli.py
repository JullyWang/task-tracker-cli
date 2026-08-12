from argparse_cli import DB_FILE, main


def test_main_dispatches_add(monkeypatch):
    called = {}

    def fake_add_task(path, description, status):
        called["args"] = (path, description, status)

    monkeypatch.setattr("argparse_cli.add_task", fake_add_task)
    monkeypatch.setattr(
        "argparse_cli.ensure_file",
        lambda _: None,
    )
    monkeypatch.setattr(
        "sys.argv",
        ["task-cli", "add", "Learn pytest", "done"],
    )

    main()

    assert called["args"] == (DB_FILE, "Learn pytest", "done")


def test_main_dispatches_update(monkeypatch):
    called = {}

    def fake_update_task(path, task_id, field, new_value):
        called["args"] = (
            path,
            task_id,
            field,
            new_value,
        )

    monkeypatch.setattr("argparse_cli.update_task", fake_update_task)
    monkeypatch.setattr("argparse_cli.ensure_file", lambda _: None)
    monkeypatch.setattr(
        "sys.argv",
        ["task-cli", "update", "123", "status", "done"],
    )

    main()

    assert called["args"] == (
        DB_FILE,
        "123",
        "status",
        "done",
    )


def test_main_dispatches_delete(monkeypatch):
    called = {}

    def fake_delete_task(path, task_id):
        called["args"] = (path, task_id)

    monkeypatch.setattr("argparse_cli.delete_task", fake_delete_task)
    monkeypatch.setattr("argparse_cli.ensure_file", lambda _: None)
    monkeypatch.setattr(
        "sys.argv",
        ["task-cli", "delete", "123"],
    )

    main()

    assert called["args"] == (
        DB_FILE,
        "123",
    )


def test_main_dispatches_list(monkeypatch):
    called = {}

    def fake_list_tasks(path):
        called["args"] = (path,)

    monkeypatch.setattr("argparse_cli.list_tasks", fake_list_tasks)
    monkeypatch.setattr("argparse_cli.ensure_file", lambda _: None)
    monkeypatch.setattr(
        "sys.argv",
        ["task-cli.py", "list"],
    )

    main()

    assert called["args"] == (DB_FILE,)


def test_main_dispatches_list_by_status(monkeypatch):
    called = {}

    def fake_list_tasks_by_status(path, status):
        called["args"] = (path, status)

    monkeypatch.setattr(
        "argparse_cli.list_tasks_by_status",
        fake_list_tasks_by_status,
    )
    monkeypatch.setattr("argparse_cli.ensure_file", lambda _: None)
    monkeypatch.setattr(
        "sys.argv",
        ["cli.py", "list-by-status", "done"],
    )

    main()

    assert called["args"] == (
        DB_FILE,
        "done",
    )


def test_main_ensures_file(monkeypatch):
    called = {"count": 0}

    def fake_ensure_file(path):
        called["count"] += 1

    monkeypatch.setattr("argparse_cli.ensure_file", fake_ensure_file)
    monkeypatch.setattr(
        "sys.argv",
        ["task-cli.py", "list"],
    )
    monkeypatch.setattr(
        "argparse_cli.list_tasks",
        lambda _: None,
    )

    main()

    assert called["count"] == 1
