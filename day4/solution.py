from tools import puzzle_runner, timed


def __fits__(sub, line):
    """
    Test whether repeating ``sub`` matches all of ``line``.

    A question mark in either string acts as a wildcard. Wildcards in
    ``sub`` are replaced with the matching character from ``line`` so that
    subsequent repetitions use the same character.

    Args:
        sub (str): Candidate substring to repeat.
        line (str): String to match against the repeated substring.

    Returns:
        bool: True if the repeated substring matches the entire line.
    """
    sub = list(sub)  # Convert string to list (mutable)
    crawler = 0
    for a in line:
        b = sub[crawler]
        if not (a == b or a == "?" or b == "?"):
            return False
        else:
            if b == "?":
                sub[crawler] = a
        crawler += 1
        if crawler == len(sub):
            crawler = 0

    return True


@timed
def part1():
    """
    Part 1 solution. Finds the length of the smallest substring that fits the line pattern.

    Returns:
        int: Length of the smallest substring that fits the line pattern.
    """
    with open(input_path) as f:
        lines = f.read().strip().split("\n")

    result = 0
    for line in lines:
        substr = ""
        for char in line:
            substr += char
            if __fits__(substr, line):
                result += len(substr)
                break

    puzzle_runner.check_demo_result(input_path, result, 16)
    print(f"Part 1: {result}")
    return result


@timed
def part2():
    """
    Part 2 solution. Finds the length of the smallest substring that fits the entire line pattern.

    Returns:
        int: Length of the smallest substring that fits the entire line pattern.
    """
    with open(input_path) as f:
        line = f.read().strip().replace("\n", "")

    substr = ""
    result = 0
    for char in line:
        substr += char
        if __fits__(substr, line):
            result += len(substr)
            break

    puzzle_runner.check_demo_result(input_path, result, 16)
    print(f"Part 2: {result}")
    return result


input_path = puzzle_runner.input_file(__file__)
part1()

puzzle_runner.DEMO = "demo_part_2.txt"
input_path = puzzle_runner.input_file(__file__)
part2()
