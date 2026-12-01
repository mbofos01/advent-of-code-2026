# Advent of Code 2026

Set up the shared tools in the virtual environment from the repository root:

```powershell
python -m pip install -e .
```

For linting, install the development dependencies and run Ruff:

```powershell
python -m pip install -e '.[dev]'
python -m ruff check .
```

With the virtual environment activated, run a solution directly from the
repository root:

```powershell
python day1\solution.py
```

Select an input file alongside the solution with `--demo` or `--real`.
These use `demo.txt` and `input.txt`, respectively. If no flag is supplied,
the demo is used.

```powershell
python day1\solution.py --real
```

Other solutions can reuse the same selection logic:

```python
from tools import puzzle_runner, read_digits

input_path = puzzle_runner.input_file(__file__)
values = read_digits(input_path)
result = sum(values)
puzzle_runner.check_demo_result(input_path, result, 42)  # replace 42 with the expected demo result
```

`check_demo_result` raises an `AssertionError` when the demo result does not
match; it does nothing for real input.

## Run all demos

GitHub Actions lints the Python code and runs all demos on pushes and pull
requests. Each day must have a `dayN` folder containing `solution.py` and
`demo.txt`; the solution should check its expected demo results with
`check_demo_result`.
