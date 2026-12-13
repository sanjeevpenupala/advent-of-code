def parse(data: str) -> dict[int, tuple]:
    depths = [int(line.strip()) for line in data.splitlines()]
    return {1: (depths,), 2: (depths,)}


def part1(depths: list[int]) -> int:
    increased_count = 0
    for idx in range(1, len(depths)):
        increased_count += depths[idx] > depths[idx - 1]
    return increased_count


def part2(depths: list[int]) -> int:
    increased_window_count = 0
    for idx in range(3, len(depths)):
        first_window_sum = depths[idx - 1] + depths[idx - 2] + depths[idx - 3]
        second_window_sum = depths[idx] + depths[idx - 1] + depths[idx - 2]
        increased_window_count += second_window_sum > first_window_sum
    return increased_window_count
