import heapq

from src.type_defs import Coord2D

push, pop = heapq.heappush, heapq.heappop  # create aliases for heapq functions


def parse(data: str) -> dict[int, tuple]:
    lines = data.splitlines()
    return {1: (lines,), 2: (lines,)}


def get_successors(
    cavern: list[list[int]], state: Coord2D
) -> list[tuple[int, Coord2D]]:
    length = len(cavern)
    row, col = state
    successors: list[tuple[int, Coord2D]] = []

    for next_row, next_col in [
        (row - 1, col),
        (row + 1, col),
        (row, col - 1),
        (row, col + 1),
    ]:
        if 0 <= next_row < length and 0 <= next_col < length:
            step_cost = cavern[next_row][next_col]
            successors.append((step_cost, (next_row, next_col)))

    return successors


def uniform_cost_search(cavern: list[list[int]]) -> int | list:
    length = len(cavern)
    start = (0, (0, 0))  # (g_cost, state)

    fringe: list[tuple[int, Coord2D]] = []
    visited: set[Coord2D] = set()
    push(fringe, start)

    while fringe:
        node = pop(fringe)
        g_cost, state = node

        if state in visited:
            continue
        visited.add(state)

        if state == (length - 1, length - 1):
            return g_cost

        successors = get_successors(cavern, state)
        for succ_step_cost, succ_state in successors:
            succ_node = (g_cost + succ_step_cost, succ_state)
            push(fringe, succ_node)

    return []


def part1(data: list[str]) -> int | list:
    cavern = [[int(chiton) for chiton in row] for row in data]
    return uniform_cost_search(cavern)


def part2(data: list[str]) -> int | list:
    length, new_length = len(data), len(data) * 5
    cavern = [[int(chiton) for chiton in row] for row in data]

    # expand remainder of first row
    for row in cavern:
        curr_row = [int(chiton) for chiton in row]
        for _ in range(4):
            next_row = [(chiton % 9) + 1 for chiton in curr_row]
            row.extend(next_row)
            curr_row = next_row

    # fill in rest of rows
    for row_idx in range(length, new_length):
        curr_row = cavern[row_idx - length]
        next_row = [(chiton % 9) + 1 for chiton in curr_row]
        cavern.append(next_row)

    return uniform_cost_search(cavern)
