from aoc_2026.utils import parse_lines


def part_one(map: str):
    rows = parse_lines(map)

    square_count = 0

    for i in range(len(rows) - 1):
        for j in range(len(rows) - 1):
            for k in range(1, len(rows) - max(i, j)):
                if (
                    rows[i][j] == "#"
                    and rows[i][j + k] == "#"
                    and rows[i + k][j] == "#"
                    and rows[i + k][j + k] == "#"
                ):
                    square_count += 1

    return square_count


def part_two(map: str):
    rows = parse_lines(map)

    square_count = 0

    for i in range(len(rows) - 1):
        for j in range(len(rows) - 1):
            for k in range(1, len(rows) - max(i, j)):
                for rotation in range(k):
                    if (
                        rows[i][j + rotation] == "#"
                        and rows[i + rotation][j + k] == "#"
                        and rows[i + k - rotation][j] == "#"
                        and rows[i + k][j + k - rotation] == "#"
                    ):
                        square_count += 1

    return square_count
