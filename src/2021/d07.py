def parse(data: str) -> dict[int, tuple]:
    crabs = list(map(int, data.strip().split(",")))
    return {1: (crabs,), 2: (crabs,)}


def explicit_sum(n: int) -> int:
    return (n * (n + 1)) // 2


def part1(crabs: list[int]) -> int:
    costs = [
        sum(abs(pos - crab) for crab in crabs)
        for pos in range(min(crabs), max(crabs) + 1)
    ]
    return min(costs)


def part2(crabs: list[int]) -> int:
    costs = [
        sum(explicit_sum(abs(pos - crab)) for crab in crabs)
        for pos in range(min(crabs), max(crabs) + 1)
    ]
    return min(costs)
