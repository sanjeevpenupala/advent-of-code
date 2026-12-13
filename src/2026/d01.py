import math
from collections import Counter


def parse(data: str) -> dict[int, tuple]:
    container_ids = [int(line) for line in data.strip().splitlines()]
    return {1: (container_ids,), 2: (container_ids,)}


def part1(container_ids: list[int]) -> int:
    top_three = Counter(container_ids).most_common(3)
    return math.prod(container_id for container_id, _count in top_three)


def part2(container_ids: list[int]) -> int:
    bottom_three = Counter(container_ids).most_common()[-3:]
    return math.prod(container_id for container_id, _count in bottom_three)
