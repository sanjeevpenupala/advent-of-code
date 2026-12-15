COLORS = "roygbv"
COLOR_TO_POSITION = {color: position for position, color in enumerate(COLORS)}


def parse(data: str) -> dict[int, tuple]:
    program = data.strip().splitlines()[0]
    return {1: (program,), 2: (program,)}


def part1(program: str) -> int:
    total_distance = 0
    position = 0
    for color in program:
        next_position = COLOR_TO_POSITION[color]
        step_distance = ((next_position - position - 1) % len(COLORS)) + 1
        total_distance += step_distance
        position = next_position
    return total_distance


def part2(program: str) -> int:
    red_instructions = [color for color in program if color == "r"]
    other_instructions = sorted(
        (color for color in program if color != "r"),
        key=lambda color: COLOR_TO_POSITION[color],
        reverse=True,
    )
    return part1("".join(red_instructions + other_instructions))
