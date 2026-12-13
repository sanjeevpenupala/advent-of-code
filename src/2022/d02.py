points = {"Rock": 1, "Paper": 2, "Scissors": 3}

beater = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}
beats = {"Rock": "Paper", "Paper": "Scissors", "Scissors": "Rock"}


def convert(letter: str) -> str:
    match letter:
        case "A" | "X":
            return "Rock"
        case "B" | "Y":
            return "Paper"
        case "C" | "Z":
            return "Scissors"
        case _:
            raise ValueError(letter)


def parse(data: str) -> dict[int, tuple]:
    lines = data.strip().splitlines()
    moves = [line.split() for line in lines]
    return {1: (moves,), 2: (moves,)}


def part1(data: list[list[str]]) -> int:
    def round_pts(opp_move: str, your_move: str) -> int:
        if beater[opp_move] == your_move:
            return points[your_move]
        if beater[your_move] == opp_move:
            return 6 + points[your_move]
        return 3 + points[your_move]

    total_pts = 0
    for opp_move, your_move in data:
        total_pts += round_pts(convert(opp_move), convert(your_move))
    return total_pts


def part2(data: list[list[str]]) -> int:
    def round_pts(opp_move: str, condition: str) -> int:
        if condition == "X":
            return points[beater[opp_move]]
        if condition == "Y":
            return 3 + points[opp_move]
        if condition == "Z":
            return 6 + points[beats[opp_move]]
        raise ValueError(condition)

    total_pts = 0
    for opp_move, condition in data:
        total_pts += round_pts(convert(opp_move), condition)
    return total_pts
