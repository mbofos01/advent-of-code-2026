import argparse
from collections.abc import Sequence
from pathlib import Path

DEMO = "demo.txt"
INPUT = "input.txt"


def input_file(solution_path: str | Path, args: Sequence[str] | None = None) -> Path:
    """Select an input file next to the solution, defaulting to the demo."""
    parser = argparse.ArgumentParser()
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--demo", dest="filename", action="store_const", const=DEMO)
    options.add_argument("--real", dest="filename", action="store_const", const=INPUT)
    parser.set_defaults(filename=DEMO)
    return Path(solution_path).resolve().parent / parser.parse_args(args).filename


def check_demo_result(input_path: str | Path, actual: object, expected: object) -> None:
    """Check the result only when the demo input was selected."""
    if Path(input_path).name == DEMO and actual != expected:
        raise AssertionError(f"Demo result: expected {expected!r}, got {actual!r}")
