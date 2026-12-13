import re

WORD_TO_NUM = {
    "one": "1",
    "two": "2",
    "three": "3",
    "four": "4",
    "five": "5",
    "six": "6",
    "seven": "7",
    "eight": "8",
    "nine": "9",
}


def parse(data: str) -> dict[int, tuple]:
    lines = data.strip().splitlines()
    return {1: (lines,), 2: (lines,)}


def part1(data: list[str]) -> int:
    total = 0
    for line in data:
        nums = re.findall(r"\d", line)
        total += int(nums[0] + nums[-1])
    return total


def part2(data: list[str]) -> int:
    total = 0
    for line in data:
        stripped = line.strip()
        pos: list[tuple[str, int]] = []

        # Add all numbers to a list of tuples (number, position)
        # First, add all number words and their positions to the list
        for key, value in WORD_TO_NUM.items():
            pos.extend((value, match.span()[0]) for match in re.finditer(key, stripped))

        # Next, add all numbers and their positions to the list
        pos.extend(
            (match.group(), match.span()[0]) for match in re.finditer(r"\d", stripped)
        )

        # Sort the list by position
        pos.sort(key=lambda x: x[1])

        # Add the first and last numbers to the sum
        total += int(pos[0][0] + pos[-1][0])

    return total
