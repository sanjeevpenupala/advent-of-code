import re
from collections.abc import Iterator
from itertools import permutations
from typing import Literal

rotations = [
    rotation
    for rotation in permutations(["x", "y", "z", "-x", "-y", "-z"], 3)
    if len({axis[-1] for axis in rotation}) == 3
]

Vec = tuple[int, ...]


def parse(data: str) -> dict[int, tuple]:
    scanners = data.split("\n\n")
    scanner_data: dict[int, list[Vec]] = {}

    for scanner in scanners:
        lines = scanner.splitlines()
        match = re.search(r"--- scanner (\d+) ---", lines[0])
        assert match is not None  # noqa: S101
        s_num = int(match[1])

        scanner_data[s_num] = []
        for line in lines[1:]:
            coords = tuple(int(val) for val in line.split(","))
            scanner_data[s_num].append(coords)

    return {1: (scanner_data,), 2: (scanner_data,)}


def manhattan_distance(c1: Vec, c2: Vec) -> int:
    return sum(abs(x) for x in tuple(x2 - x1 for x1, x2 in zip(c1, c2, strict=False)))


def convert_coords(loc: Vec, coords: list[Vec]) -> list[Vec]:
    return [
        tuple(x1 + x2 for x1, x2 in zip(loc, coord, strict=False)) for coord in coords
    ]


def slopes_and_distances(coords: list[Vec]) -> dict[tuple[Vec, float], tuple[Vec, Vec]]:
    def slope(c1: Vec, c2: Vec) -> Vec:
        return tuple(x2 - x1 for x1, x2 in zip(c1, c2, strict=False))

    def distance(c1: Vec, c2: Vec) -> float:
        return sum((x2 - x1) ** 2 for x1, x2 in zip(c1, c2, strict=False)) ** 0.5

    sads: dict[tuple[Vec, float], tuple[Vec, Vec]] = {}
    for c1 in coords:
        for c2 in coords:
            if c1 == c2:
                continue
            s, d = slope(c1, c2), distance(c1, c2)
            sads[(s, d)] = (c1, c2)

    return sads


def find_overlap(
    s1_sads: dict[tuple[Vec, float], tuple[Vec, Vec]],
    s2_sads: dict[tuple[Vec, float], tuple[Vec, Vec]],
) -> Vec | Literal[False]:
    overlap_beacons: dict[Vec, Vec] = {}

    for sad, s2_pair in s2_sads.items():
        if len(overlap_beacons) >= 12:
            s1c, s2c = next(iter(overlap_beacons.items()))
            return tuple(x1 - x2 for x1, x2 in zip(s1c, s2c, strict=False))
        if sad in s1_sads:
            overlap_beacons.update(zip(s1_sads[sad], s2_pair, strict=False))

    return False


def rotate(coords: list[Vec]) -> Iterator[list[Vec]]:
    for rotation in rotations:
        yield [
            (eval(rotation[0]), eval(rotation[1]), eval(rotation[2]))  # noqa: S307
            for x, y, z in coords
        ]


def assemble_map(
    beacons: set[Vec], scanner_locs: dict[int, Vec], scanners: dict[int, list[Vec]]
) -> None:
    for s1 in range(len(scanners)):
        if s1 not in scanner_locs:
            continue
        s1_coords = scanners[s1]
        s1_sads = slopes_and_distances(s1_coords)

        for s2 in range(len(scanners)):
            if s2 in scanner_locs:
                continue

            for s2_coords in rotate(scanners[s2]):
                s2_sads = slopes_and_distances(s2_coords)
                if s2_loc := find_overlap(s1_sads, s2_sads):
                    new_coords = convert_coords(s2_loc, s2_coords)
                    if len(beacons & set(new_coords)) < 12:
                        continue

                    scanner_locs[s2], scanners[s2] = s2_loc, new_coords
                    beacons.update(scanners[s2])
                    break


def part1(scanners: dict[int, list[Vec]]) -> int:
    beacons = set(scanners[0])
    scanner_locs: dict[int, Vec] = {0: (0, 0)}

    while len(scanner_locs) < len(scanners):
        assemble_map(beacons, scanner_locs, scanners)

    return len(beacons)


def part2(scanners: dict[int, list[Vec]]) -> int:
    beacons = set(scanners[0])
    scanner_locs: dict[int, Vec] = {0: (0, 0)}

    while len(scanner_locs) < len(scanners):
        assemble_map(beacons, scanner_locs, scanners)

    return max(
        manhattan_distance(scanner_locs[s1], scanner_locs[s2])
        for s1 in range(len(scanner_locs))
        for s2 in range(s1, len(scanner_locs))
    )
