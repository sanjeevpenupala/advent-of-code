def parse(data: str) -> dict[int, tuple]:
    elfs_cals = []
    elf_total_cals = 0
    for line in data.splitlines():
        stripped = line.strip()
        if not stripped:
            elfs_cals.append(elf_total_cals)
            elf_total_cals = 0
        else:
            cals = int(stripped)
            elf_total_cals += cals
    return {1: (elfs_cals,), 2: (elfs_cals,)}


def part1(elfs_cals: list[int]) -> int:
    return max(elfs_cals)


def part2(elfs_cals: list[int]) -> int:
    return sum(sorted(elfs_cals, reverse=True)[:3])
