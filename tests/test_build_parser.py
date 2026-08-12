import pytest
from argparse_cli import build_parser


class TestBehavior:
    def test_build_parser_add(self):
        parser = build_parser()

        args = parser.parse_args(["add", "Learn pytest", "done"])

        assert args.command == "add"
        assert args.description == "Learn pytest"
        assert args.status == "done"

    def test_build_parser_update(self):
        parser = build_parser()
        args = parser.parse_args(["update", "123", "status", "done"])

        assert args.command == "update"
        assert args.task_id == "123"
        assert args.field == "status"
        assert args.value == "done"

    def test_build_parser_delete(self):
        parser = build_parser()

        args = parser.parse_args(["delete", "123"])

        assert args.command == "delete"
        assert args.task_id == "123"

    def test_build_parser_list(self):
        parser = build_parser()

        args = parser.parse_args(["list"])

        assert args.command == "list"

    def test_build_parser_list_by_status(self):
        parser = build_parser()

        args = parser.parse_args(["list-by-status", "done"])

        assert args.command == "list-by-status"
        assert args.status == "done"


class TestException:
    def test_build_parser_rejects_invalid_status(self):
        parser = build_parser()

        with pytest.raises(SystemExit):
            parser.parse_args(["add", "Learn pytest", "invalid"])

    def test_build_parser_requires_command(self):
        parser = build_parser()

        with pytest.raises(SystemExit):
            parser.parse_args([])
