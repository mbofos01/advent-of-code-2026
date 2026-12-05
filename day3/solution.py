from tools import puzzle_runner, read_grid, timed


@timed
def part1(data):
    """
    Count the axis-aligned squares whose four corners are all "#".

    Args:
        data (list[list[str]]): The grid of characters.

    Returns:
        int: The number of axis-aligned squares found.
    """
    result = 0
    for row_index, row in enumerate(data):
        for col_index, cell in enumerate(row):
            if cell == "#":
                for size in range(1, len(row[col_index:])):
                    try:
                        if (
                            row[col_index + size] == "#"
                            and data[row_index + size][col_index + size] == "#"
                            and data[row_index + size][col_index] == "#"
                        ):
                            result += 1
                    except IndexError:
                        break

    puzzle_runner.check_demo_result(input_path, result, 1)
    print(f"Part 1: {result}")
    return result


def __same__(square_one, square_two):
    """
    Check whether two squares have the same corners, ignoring order.

    Args:
        square_one (tuple): Four (row, col) corners.
        square_two (tuple): Four (row, col) corners.

    Returns:
        bool: True if both squares contain the same corners.
    """
    return set(square_one) == set(square_two)


def __sort__(*corners):
    """
    Sort the corners so the same square always yields the same tuple.

    Args:
        *corners (tuple[int, int]): The (row, col) corners of a square.

    Returns:
        tuple: The corners in sorted order, usable as a set entry.
    """
    return tuple(sorted(corners))


def __valid__(right, left, down, up, max_row, max_col):
    """
    Check that four corners are inside the grid and are all distinct.

    Args:
        right (tuple[int, int]): The "right" corner as (row, col).
        left (tuple[int, int]): The "left" corner as (row, col).
        down (tuple[int, int]): The "down" corner as (row, col).
        up (tuple[int, int]): The "up" (starting) corner as (row, col).
        max_row (int): The number of rows in the grid.
        max_col (int): The number of columns in the grid.

    Returns:
        bool: True if the corners form a candidate square worth checking.
    """
    return (
        right[0] >= 0
        and right[1] >= 0
        and left[0] >= 0
        and left[1] >= 0
        and down[0] >= 0
        and down[1] >= 0
        and up[0] >= 0
        and up[1] >= 0
        and right[0] < max_row
        and right[1] < max_col
        and left[0] < max_row
        and left[1] < max_col
        and down[0] < max_row
        and down[1] < max_col
        and up[0] < max_row
        and up[1] < max_col
        and right != left
        and right != down
        and right != up
        and left != down
        and left != up
        and down != up
    )


@timed
def part2(data):
    """
    Count the unique squares, tilted or not, whose corners are all "#".

    Args:
        data (list[list[str]]): The grid of characters.

    Returns:
        int: The number of distinct squares found.
    """
    items = set()
    for row_index, row in enumerate(data):
        for col_index, cell in enumerate(row):
            if cell == "#":
                offset_max = len(row) - col_index
                for offset in range(1, offset_max):
                    right = (row_index, col_index + offset)
                    down = (row_index + offset, col_index + offset)
                    left = (row_index + offset, col_index)
                    up = (row_index, col_index)
                    if (
                        __valid__(
                            right=right,
                            left=left,
                            down=down,
                            up=up,
                            max_row=len(data),
                            max_col=len(data[0]),
                        )
                        and data[right[0]][right[1]] == "#"
                        and data[down[0]][down[1]] == "#"
                        and data[left[0]][left[1]] == "#"
                    ):
                        items.add(__sort__((row_index, col_index), right, down, left))

                vert_max = len(data) - row_index
                horiz_max = len(data[0]) - col_index
                for vertical_offset in range(1, vert_max):
                    for horizontal_offset in range(1, horiz_max):
                        right = (
                            row_index + vertical_offset,
                            col_index + horizontal_offset,
                        )
                        left = (
                            row_index + horizontal_offset,
                            col_index - vertical_offset,
                        )
                        down = (
                            left[0] + vertical_offset,
                            left[1] + horizontal_offset,
                        )
                        up = (row_index, col_index)
                        if (
                            __valid__(
                                right=right,
                                left=left,
                                down=down,
                                up=up,
                                max_row=len(data),
                                max_col=len(data[0]),
                            )
                            and data[right[0]][right[1]] == "#"
                            and data[left[0]][left[1]] == "#"
                            and data[down[0]][down[1]] == "#"
                        ):
                            items.add(
                                __sort__((row_index, col_index), right, down, left)
                            )

    result = len(items)
    puzzle_runner.check_demo_result(input_path, result, 196)
    print(f"Part 2: {result}")
    return result


input_path = puzzle_runner.input_file(__file__)
data = read_grid(input_path)

part1(data)

puzzle_runner.DEMO = "demo_part_2.txt"
input_path = puzzle_runner.input_file(__file__)
data = read_grid(input_path)

part2(data)
