def parse(data: str) -> dict[int, tuple]:
    lines = data.strip().splitlines()
    return {1: (lines,), 2: (lines,)}


def part1(data: list[str]) -> int:
    complete_overlap_pairs = 0
    for line in data:
        elf1, elf2 = line.strip().split(",")
        elf1 = tuple(map(int, elf1.split("-")))
        elf2 = tuple(map(int, elf2.split("-")))

        overlap = (max(elf1[0], elf2[0]), min(elf1[1], elf2[1]))
        complete_overlap_pairs += overlap in (elf1, elf2)
    return complete_overlap_pairs


def part2(data: list[str]) -> int:
    overlap_pairs = 0
    for line in data:
        elf1, elf2 = line.strip().split(",")
        elf1 = tuple(map(int, elf1.split("-")))
        elf2 = tuple(map(int, elf2.split("-")))

        overlap = (max(elf1[0], elf2[0]), min(elf1[1], elf2[1]))
        overlap_pairs += overlap[0] <= overlap[1]
    return overlap_pairs
