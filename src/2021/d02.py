def parse(data: str) -> dict[int, tuple]:
    commands = data.splitlines()
    return {1: (commands,), 2: (commands,)}


def part1(commands: list[str]) -> int:
    position = {"horizontal": 0, "depth": 0}
    for command in commands:
        direction, units = command.split()
        units = int(units)
        if direction == "forward":
            position["horizontal"] += units
        elif direction == "down":
            position["depth"] += units
        elif direction == "up":
            position["depth"] -= units
    return position["horizontal"] * position["depth"]


def part2(commands: list[str]) -> int:
    position = {"horizontal": 0, "depth": 0, "aim": 0}
    for command in commands:
        direction, units = command.split()
        units = int(units)
        if direction == "forward":
            position["horizontal"] += units
            position["depth"] += units * position["aim"]
        elif direction == "down":
            position["aim"] += units
        elif direction == "up":
            position["aim"] -= units
    return position["horizontal"] * position["depth"]
