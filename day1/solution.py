from collections import Counter

from tools import puzzle_runner, read_digits, timed

input_path = puzzle_runner.input_file(__file__)
numbers = read_digits(input_path)

counter = Counter(numbers)


@timed
def part1(counter):
    """
    Calculate the product of the counts of the three most common items in the counter.

    Args:
        counter (Counter): A Counter object containing the counts of each number.

    Returns:
        int: The product of the counts of the three most common items.
    """
    product = 1

    for item, _ in counter.most_common(3):
        product *= item

    puzzle_runner.check_demo_result(input_path, product, 186276)
    print(f"Part 1: Product of the counts of the three most common items: {product}")
    return product


@timed
def part2(counter):
    """
    Calculate the product of the counts of the three least common items in the counter.

    Args:
        counter (Counter): A Counter object containing the counts of each number.

    Returns:
        int: The product of the counts of the three least common items.
    """
    product = 1
    for item, _ in counter.most_common()[-3:]:
        product *= item

    puzzle_runner.check_demo_result(input_path, product, 193050)
    print(f"Part 2: Product of the counts of the three least common items: {product}")
    return product


part1(counter)
part2(counter)
