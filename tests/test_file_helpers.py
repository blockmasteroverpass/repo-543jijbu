"""Comprehensive tests for file_helpers module (previously 18% coverage)."""

import json
import os
import tempfile

import pytest

from src.utils.file_helpers import (
    ensure_directory,
    file_checksum,
    file_size,
    list_files,
    read_csv,
    read_json,
    write_csv,
    write_json,
)


@pytest.fixture
def tmp_dir():
    with tempfile.TemporaryDirectory() as d:
        yield d


class TestReadJson:
    def test_valid_json(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        with open(path, "w") as f:
            json.dump({"key": "value"}, f)
        assert read_json(path) == {"key": "value"}

    def test_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_json(os.path.join(tmp_dir, "missing.json"))

    def test_wrong_extension(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.txt")
        with open(path, "w") as f:
            f.write("{}")
        with pytest.raises(ValueError):
            read_json(path)


class TestWriteJson:
    def test_write_and_read_back(self, tmp_dir):
        path = os.path.join(tmp_dir, "out.json")
        data = {"name": "test", "values": [1, 2, 3]}
        write_json(path, data)
        with open(path, "r") as f:
            result = json.load(f)
        assert result == data

    def test_creates_parent_dirs(self, tmp_dir):
        path = os.path.join(tmp_dir, "a", "b", "out.json")
        write_json(path, {"ok": True})
        assert os.path.exists(path)


class TestReadCsv:
    def test_with_header(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        with open(path, "w") as f:
            f.write("name,age\nAlice,30\nBob,25\n")
        result = read_csv(path, has_header=True)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[1]["age"] == "25"

    def test_without_header(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        with open(path, "w") as f:
            f.write("Alice,30\nBob,25\n")
        result = read_csv(path, has_header=False)
        assert result == [["Alice", "30"], ["Bob", "25"]]

    def test_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_csv(os.path.join(tmp_dir, "missing.csv"))


class TestWriteCsv:
    def test_write_dicts(self, tmp_dir):
        path = os.path.join(tmp_dir, "out.csv")
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        write_csv(path, data)
        result = read_csv(path)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"

    def test_write_lists(self, tmp_dir):
        path = os.path.join(tmp_dir, "out.csv")
        data = [["Alice", "30"], ["Bob", "25"]]
        write_csv(path, data)
        result = read_csv(path, has_header=False)
        assert result == data

    def test_empty_data_raises(self, tmp_dir):
        path = os.path.join(tmp_dir, "out.csv")
        with pytest.raises(ValueError):
            write_csv(path, [])

    def test_creates_parent_dirs(self, tmp_dir):
        path = os.path.join(tmp_dir, "x", "y", "out.csv")
        data = [{"a": "1"}]
        write_csv(path, data)
        assert os.path.exists(path)

    def test_custom_fieldnames(self, tmp_dir):
        path = os.path.join(tmp_dir, "out.csv")
        data = [{"a": 1, "b": 2, "c": 3}]
        write_csv(path, data, fieldnames=["a", "b", "c"])
        result = read_csv(path)
        assert result[0]["a"] == "1"


class TestFileChecksum:
    def test_sha256(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "w") as f:
            f.write("hello")
        checksum = file_checksum(path, algorithm="sha256")
        assert isinstance(checksum, str)
        assert len(checksum) == 64

    def test_md5(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "w") as f:
            f.write("hello")
        checksum = file_checksum(path, algorithm="md5")
        assert len(checksum) == 32

    def test_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            file_checksum(os.path.join(tmp_dir, "missing.txt"))

    def test_unsupported_algorithm(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "w") as f:
            f.write("hello")
        with pytest.raises(ValueError):
            file_checksum(path, algorithm="notreal")


class TestEnsureDirectory:
    def test_creates_dir(self, tmp_dir):
        path = os.path.join(tmp_dir, "new_dir")
        ensure_directory(path)
        assert os.path.isdir(path)

    def test_nested_dirs(self, tmp_dir):
        path = os.path.join(tmp_dir, "a", "b", "c")
        ensure_directory(path)
        assert os.path.isdir(path)

    def test_already_exists(self, tmp_dir):
        ensure_directory(tmp_dir)
        assert os.path.isdir(tmp_dir)


class TestListFiles:
    def test_basic(self, tmp_dir):
        for name in ["a.txt", "b.txt", "c.py"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        result = list_files(tmp_dir)
        assert len(result) == 3

    def test_pattern(self, tmp_dir):
        for name in ["a.txt", "b.txt", "c.py"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        result = list_files(tmp_dir, pattern="*.txt")
        assert len(result) == 2

    def test_recursive(self, tmp_dir):
        sub = os.path.join(tmp_dir, "sub")
        os.makedirs(sub)
        with open(os.path.join(tmp_dir, "top.txt"), "w") as f:
            f.write("")
        with open(os.path.join(sub, "nested.txt"), "w") as f:
            f.write("")
        result = list_files(tmp_dir, recursive=True)
        assert len(result) == 2

    def test_directory_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            list_files(os.path.join(tmp_dir, "nope"))

    def test_not_a_directory(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "w") as f:
            f.write("")
        with pytest.raises(NotADirectoryError):
            list_files(path)


class TestFileSize:
    def test_bytes(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "w") as f:
            f.write("hello")
        size = file_size(path, unit="bytes")
        assert size == 5

    def test_kb(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "wb") as f:
            f.write(b"x" * 1024)
        size = file_size(path, unit="kb")
        assert size == 1.0

    def test_mb(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "wb") as f:
            f.write(b"x" * (1024 * 1024))
        size = file_size(path, unit="mb")
        assert size == 1.0

    def test_file_not_found(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            file_size(os.path.join(tmp_dir, "missing.txt"))

    def test_unsupported_unit(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "w") as f:
            f.write("hello")
        with pytest.raises(ValueError):
            file_size(path, unit="tb")
