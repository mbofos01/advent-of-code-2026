from pathlib import Path


def read_digits(file_path: str | Path) -> list[int]:
    """Read one integer per line from a file."""
    with Path(file_path).open(encoding="utf-8") as file:
        return [int(line.strip()) for line in file if line.strip()]
