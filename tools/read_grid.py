from pathlib import Path


def read_grid(file_path: str | Path) -> list[list[str]]:
    """Read a file into a 2D array of characters, one row per line."""
    with Path(file_path).open(encoding="utf-8") as file:
        return [list(line.rstrip("\r\n")) for line in file if line.strip()]
