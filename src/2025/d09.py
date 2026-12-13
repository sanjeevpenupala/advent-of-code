from itertools import combinations

from src.type_defs import Coord2D


def parse(data: str) -> dict[int, tuple]:
    coordinates = [
        tuple(map(int, line.split(","))) for line in data.strip().splitlines()
    ]
    return {1: (coordinates,), 2: (coordinates,)}


def part1(coordinates: list[Coord2D]) -> int:
    def get_rectangle_area(coord1: Coord2D, coord2: Coord2D) -> int:
        return (abs(coord1[0] - coord2[0]) + 1) * (abs(coord1[1] - coord2[1]) + 1)

    return max(
        get_rectangle_area(coord1, coord2)
        for coord1, coord2 in combinations(coordinates, 2)
    )


def part2(coordinates: list[Coord2D]) -> int:
    return 0
