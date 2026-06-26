"""File system helper utilities."""

import csv
import hashlib
import json
from pathlib import Path


def read_json(filepath):
    """Read and parse a JSON file."""
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not filepath.suffix == ".json":
        raise ValueError("File must have .json extension")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath, data, indent=2):
    """Write data to a JSON file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def read_csv(filepath, has_header=True):
    """Read a CSV file and return a list of rows (or dicts if header present)."""
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        if has_header:
            reader = csv.DictReader(f)
            return list(reader)
        reader = csv.reader(f)
        return list(reader)


def write_csv(filepath, data, fieldnames=None):
    """Write data to a CSV file."""
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    if not data:
        raise ValueError("Data must not be empty")
    if fieldnames is None and isinstance(data[0], dict):
        fieldnames = list(data[0].keys())
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        if fieldnames:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        else:
            writer = csv.writer(f)
            writer.writerows(data)


def file_checksum(filepath, algorithm="sha256"):
    """Calculate the checksum of a file."""
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if algorithm not in hashlib.algorithms_available:
        raise ValueError(f"Unsupported algorithm: {algorithm}")
    h = hashlib.new(algorithm)
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_directory(path):
    """Create a directory and all parent directories if they don't exist."""
    Path(path).mkdir(parents=True, exist_ok=True)


def list_files(directory, pattern="*", recursive=False):
    """List files in a directory matching a pattern."""
    directory = Path(directory)
    if not directory.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"Not a directory: {directory}")
    if recursive:
        return [str(p) for p in directory.rglob(pattern) if p.is_file()]
    return [str(p) for p in directory.glob(pattern) if p.is_file()]


def file_size(filepath, unit="bytes"):
    """Get the size of a file in the specified unit."""
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    size_bytes = filepath.stat().st_size
    units = {
        "bytes": 1,
        "kb": 1024,
        "mb": 1024**2,
        "gb": 1024**3,
    }
    if unit.lower() not in units:
        raise ValueError(f"Unsupported unit: {unit}. Use: {list(units.keys())}")
    return size_bytes / units[unit.lower()]
