import enum

from tools import puzzle_runner, timed
from itertools import product


TOTAL_OPS = 3
THRESHOLD = 4


class ActionType(enum.Enum):
    NUMBER = 1
    MULTIPLY = 2
    DIVIDE = 3
    TRANSPOSE = 4
    OCT = 5
    BKSP = 6


class Action:
    """Represents a microwave button action."""

    def __init__(self, expression):
        expression = expression.strip("[]")
        self.expression = expression
        if expression.isdigit():
            self.value = int(expression)
            self.type = ActionType.NUMBER
        elif "*" in expression:
            n = expression.split("*")[1]
            self.value = int(n)
            self.type = ActionType.MULTIPLY
        elif "/" in expression:
            n = expression.split("/")[1]
            self.value = int(n)
            self.type = ActionType.DIVIDE
        elif "->" in expression:
            n1, n2 = expression.split("->")
            self.value = (int(n1), int(n2))
            self.type = ActionType.TRANSPOSE
        elif "oct" in expression:
            self.type = ActionType.OCT
            self.value = None
        elif "bksp" in expression:
            self.type = ActionType.BKSP
            self.value = None

    def __str__(self):
        return f"Action(type={self.type.name}, value={self.value})"

    def __repr__(self):
        return self.__str__()


def __apply_action__(action, value, safety=False):
    """
    Apply an action to the current value.

    Args:
        action (Action): The action to apply.
        value (int): The current value.
        safety (bool): If True, enforce the 4-digit limit.

    Returns:
        int: The new value after applying the action.
    """
    reserve = value
    if action.type == ActionType.NUMBER:
        value = str(value)
        value += str(action.value)
        value = int(value)

        if safety and len(str(value)) > THRESHOLD:
            return reserve
        return value

    elif action.type == ActionType.MULTIPLY:
        value = value * action.value

        if safety and len(str(value)) > THRESHOLD:
            return reserve
        return value

    elif action.type == ActionType.DIVIDE:
        value = value // action.value

        if safety and len(str(value)) > THRESHOLD:
            return reserve
        return value

    elif action.type == ActionType.TRANSPOSE:
        n1, n2 = action.value
        value = int(str(value).replace(str(n1), str(n2)))

        if safety and len(str(value)) > THRESHOLD:
            return reserve
        return value

    elif action.type == ActionType.OCT:
        octal = oct(value)
        value = int(octal[2:])

        if safety and len(str(value)) > THRESHOLD:
            return reserve
        return value

    elif action.type == ActionType.BKSP:
        s = str(value)
        s = s[:-1]
        value = int(s) if s else 0

        if safety and len(str(value)) > THRESHOLD:
            return reserve
        return value

    raise ValueError(f"Unsupported action type: {action.type}")


@timed
def part1():
    """
    Find all reachable numbers with at most 3 button presses.

    Returns:
        int: Sum of all distinct numbers reachable.
    """
    with open(input_path) as f:
        actions_strings = f.read().strip().split(" ")

    actions = set()
    for act in actions_strings:
        action = Action(act)
        actions.add(action)

    results = set()

    for action_count in range(TOTAL_OPS + 1):
        combos = list(product(actions, repeat=action_count))
        for combo in combos:
            value = 0
            for action in combo:
                value = __apply_action__(action, value)
                results.add(value)

    result = sum(results)
    puzzle_runner.check_demo_result(input_path, result, 4268)
    print(f"Part 1: {result}")
    return result


@timed
def part2():
    """
    Find all reachable numbers with any number of presses (respecting 4-digit limit).

    Returns:
        int: Sum of all distinct numbers reachable.
    """
    with open(input_path) as f:
        actions_strings = f.read().strip().split(" ")

    actions = set()
    for act in actions_strings:
        action = Action(act)
        actions.add(action)

    results = set()
    visited = set()

    results.add(0)

    while results - visited:
        start = (results - visited).pop()
        visited.add(start)

        for action in actions:
            new_value = __apply_action__(action, start, safety=True)
            results.add(new_value)

    result = sum(results)

    puzzle_runner.check_demo_result(input_path, result, 35332647)
    print(f"Part 2: {result}")
    return result


input_path = puzzle_runner.input_file(__file__)
part1()

input_path = puzzle_runner.input_file(__file__)
part2()
