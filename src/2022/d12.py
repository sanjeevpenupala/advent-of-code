from collections import deque
from typing import Any


def parse(data: str) -> dict[int, tuple]:
    lines = data.strip().splitlines()
    return {1: (lines,), 2: (lines,)}


def elevation(letter: str) -> int:
    if letter == "S":
        return ord("a")
    if letter == "E":
        return ord("z")
    return ord(letter)


def get_successors(
    height_map: list[str], state_x: int, state_y: int
) -> list[tuple[int, int]]:
    curr_elevation = elevation(height_map[state_x][state_y])

    all_successors = [
        (state_x, state_y + 1),
        (state_x, state_y - 1),
        (state_x + 1, state_y),
        (state_x - 1, state_y),
    ]
    return [
        succ
        for succ in all_successors
        if 0 <= succ[0] < len(height_map)
        and 0 <= succ[1] < len(height_map[0])
        and elevation(height_map[succ[0]][succ[1]]) - curr_elevation <= 1
    ]


def part1(height_map: list[str]) -> float:
    def bfs(height_map: list[str], start_state: tuple[int, int]) -> float:
        start: dict[str, Any] = {"state": start_state, "cost": 0}

        fringe, visited = deque(), set()
        fringe.append(start)

        while fringe:
            node = fringe.popleft()  # Unpack next node from fringe

            if node.get("state") in visited:
                continue
            visited.add(node.get("state"))  # Add state to visited set

            state_x, state_y = node.get("state")
            if height_map[state_x][state_y] == "E":
                return node.get("cost")  # Return path cost if goal state is reached

            # Add successors to the fringe
            successors = get_successors(height_map, state_x, state_y)
            for succ_state in successors:
                succ_node = {"state": succ_state, "cost": node.get("cost") + 1}
                fringe.append(succ_node)

        return float("inf")  # Return infinity if no path is found

    for ri, row in enumerate(height_map):
        for ci, ele in enumerate(row):
            if ele == "S":
                start_state = (ri, ci)
                break

    return bfs(height_map, start_state)


def part2(height_map: list[str]) -> float:
    def bfs(height_map: list[str], start_state: tuple[int, int]) -> float:
        start: dict[str, Any] = {"state": start_state, "cost": 0}

        fringe, visited = deque(), set()
        fringe.append(start)

        while fringe:
            node = fringe.popleft()  # Unpack next node from fringe

            if node.get("state") in visited:
                continue
            visited.add(node.get("state"))  # Add state to visited set

            state_x, state_y = node.get("state")
            if height_map[state_x][state_y] == "a":
                return node.get("cost")  # Return path cost if goal state is reached

            # Add successors to the fringe
            successors = get_successors(height_map, state_x, state_y)
            for succ_state in successors:
                succ_node = {"state": succ_state, "cost": node.get("cost") + 1}
                fringe.append(succ_node)

        return float("inf")  # Return infinity if no path is found

    for ri, row in enumerate(height_map):
        for ci, ele in enumerate(row):
            if ele == "E":
                start_state = (ri, ci)
                break

    return bfs(height_map, start_state)
