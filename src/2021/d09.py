import math


def parse(data: str) -> dict[int, tuple]:
    hmap = [list(map(int, list(row))) for row in data.splitlines()]
    return {1: (hmap,), 2: (hmap,)}


def check_low_point(hmap: list[list[int]], row: int, col: int) -> bool:
    point = hmap[row][col]
    row_size, col_size = len(hmap), len(hmap[0])

    up_point = hmap[row - 1][col] if row - 1 >= 0 else 10
    left_point = hmap[row][col - 1] if col - 1 >= 0 else 10
    right_point = hmap[row][col + 1] if col + 1 < col_size else 10
    down_point = hmap[row + 1][col] if row + 1 < row_size else 10

    return all(
        point < adj_point
        for adj_point in [up_point, left_point, right_point, down_point]
    )


def part1(hmap: list[list[int]]) -> int:
    row_size, col_size = len(hmap), len(hmap[0])
    low_points = [
        hmap[row][col]
        for row in range(row_size)
        for col in range(col_size)
        if check_low_point(hmap, row, col)
    ]

    return sum(low_point + 1 for low_point in low_points)


def part2(hmap: list[list[int]]) -> int:
    def find_basin_size(
        hmap: list[list[int]], row: int, col: int, visited: set[tuple[int, int]]
    ) -> int:
        if (
            not 0 <= row < len(hmap)
            or not 0 <= col < len(hmap[0])
            or (row, col) in visited
            or hmap[row][col] == 9
        ):
            return 0

        visited.add((row, col))
        return (
            find_basin_size(hmap, row - 1, col, visited)
            + find_basin_size(hmap, row + 1, col, visited)
            + find_basin_size(hmap, row, col - 1, visited)
            + find_basin_size(hmap, row, col + 1, visited)
            + 1
        )

    # Find low points
    row_size, col_size = len(hmap), len(hmap[0])
    low_points = [
        (row, col)
        for row in range(row_size)
        for col in range(col_size)
        if check_low_point(hmap, row, col)
    ]

    # Find basin sizes
    top_three_basins = sorted(
        [find_basin_size(hmap, row, col, set()) for row, col in low_points],
        reverse=True,
    )[:3]
    return math.prod(top_three_basins)
