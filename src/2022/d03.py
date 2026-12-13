import string
from itertools import islice

priority = {
    let: p + 1 for p, let in enumerate(string.ascii_lowercase + string.ascii_uppercase)
}


def parse(data: str) -> dict[int, tuple]:
    lines = data.strip().splitlines()
    return {1: (lines,), 2: (lines,)}


def part1(data: list[str]) -> int:
    priority_sum = 0
    for line in data:
        rucksack = line.strip()
        compartments = rucksack[: len(rucksack) // 2], rucksack[len(rucksack) // 2 :]
        common_item_type = next(iter(set(compartments[0]) & set(compartments[1])))
        priority_sum += priority[common_item_type]
    return priority_sum


def part2(data: list[str]) -> int:
    priority_sum = 0
    it = iter(data)
    while elf_group := list(islice(it, 3)):
        common_item_type = next(
            iter(set.intersection(*[set(rucksack.strip()) for rucksack in elf_group]))
        )
        priority_sum += priority[common_item_type]
    return priority_sum
