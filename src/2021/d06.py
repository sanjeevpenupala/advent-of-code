from collections import Counter


def parse(data: str) -> dict[int, tuple]:
    fishes = list(map(int, data.strip().split(",")))
    return {1: (fishes,), 2: (fishes,)}


def part1(fishes: list[int]) -> int:
    for _ in range(80):
        for idx, fish in enumerate(fishes):
            if fish == 0:
                fishes[idx] = 7
                fishes.append(9)
        fishes = [fish - 1 for fish in fishes]
    return len(fishes)


def part2(fishes: list[int]) -> int:
    timers = Counter(dict.fromkeys(range(10), 0))
    fish_counts = Counter(fishes)
    fish_counts.update(timers)

    for _ in range(256):
        fish_counts[7] += fish_counts.get(0, 0)
        fish_counts[9] += fish_counts.get(0, 0)
        fish_counts = Counter(
            {fish: fish_counts.get(fish + 1, 0) for fish in fish_counts}
        )

    return sum(fish_counts.values())
