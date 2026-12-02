from pathlib import Path


def read_string(file_path: str | Path) -> str:
    """Read the entire file contents as a simple string."""
    with Path(file_path).open(encoding="utf-8") as file:
        return file.read()
