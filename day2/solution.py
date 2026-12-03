from collections import Counter

from tools import puzzle_runner, read_string, timed

stack = ["r", "o", "y", "g", "b", "v"]


def __calc__(letter, position):
    """Calculate the distance to the next occurrence of a letter in the stack.

    Args:
        letter (str): The letter to find in the stack.
        position (int): The current position in the stack.

    Returns:
        tuple: A tuple containing the distance to the next occurrence and the index of the letter in the stack.
    """
    counter = 0
    exit_condition = False
    position += 1
    while not exit_condition:
        for index in range(position, len(stack)):
            counter += 1
            if stack[index] == letter:
                exit_condition = True
                break
        position = 0
    return counter, index


@timed
def part1(data):
    """
    Part 1 solution.

    Args:
        data: The parsed input data.

    Returns:
        int: The result for part 1.
    """
    distance = 0
    index = 0
    for letter in data:
        added_distance, index = __calc__(letter, index)
        distance += added_distance

    puzzle_runner.check_demo_result(input_path, distance, 16)
    print(f"Part 1: {distance}")
    return distance


def __strategies__():
    """
    Calculate the optimal distances for each starting letter in the stack.

    Returns:
        dict: A dictionary mapping each starting letter to a list of tuples containing letters and their distances, sorted by distance in descending order.
    """
    strategies = {}
    for starting in stack:
        start = stack.index(starting)
        distances = {}
        for let in stack:
            dist, _ = __calc__(let, start)
            distances[let] = dist
        strategies[starting] = sorted(
            distances.items(), key=lambda x: x[1], reverse=True
        )
    return strategies


@timed
def part2(data):
    """
    Part 2 solution.

    Args:
        data: The parsed input data.

    Returns:
        int: The result for part 2.
    """
    result = 0
    # data = "rybryb"
    letters = Counter(data)
    letter = max(letters, key=letters.get)
    while sum(letters.values()) > 0:
        for opt, dist in __strategies__()[letter]:
            if letters[opt] > 0:
                letters[opt] -= 1
                result += dist
                letter = opt
                break

    puzzle_runner.check_demo_result(input_path, result, 32)
    print(f"Part 2: {result}")
    return result


input_path = puzzle_runner.input_file(__file__)
waypoint = read_string(input_path)


part1(waypoint)

puzzle_runner.DEMO = "demo_part_2.txt"
input_path = puzzle_runner.input_file(__file__)
waypoint = read_string(input_path)
part2(waypoint)
