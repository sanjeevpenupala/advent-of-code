def parse(data: str) -> dict[int, tuple]:
    energy = [list(map(int, list(row))) for row in data.splitlines()]
    return {1: (energy,), 2: (energy,)}


def check_flash(energy: list[list[int]], row: int, col: int) -> int:
    if 0 <= energy[row][col] <= 9:
        return 0
    energy[row][col] = 0
    row_length, col_length = len(energy), len(energy[0])
    next_flashes = 0

    for row_bit in [-1, 0, 1]:
        for col_bit in [-1, 0, 1]:
            if row_bit == col_bit == 0:
                continue

            next_row, next_col = row + row_bit, col + col_bit
            if (0 <= next_row < row_length) and (0 <= next_col < col_length):
                energy[next_row][next_col] += energy[next_row][next_col] != 0
                next_flashes += check_flash(energy, next_row, next_col)

    return 1 + next_flashes


def part1(energy: list[list[int]]) -> int:
    row_length, col_length = len(energy), len(energy[0])
    flash_count = 0
    for _ in range(100):
        energy = [[x + 1 for x in row] for row in energy]
        flash_count += sum(
            check_flash(energy, row, col)
            for row in range(row_length)
            for col in range(col_length)
        )
    return flash_count


def part2(energy: list[list[int]]) -> int:
    row_length, col_length = len(energy), len(energy[0])
    total_octopuses = row_length * col_length
    flash_count = step = 0

    while flash_count != total_octopuses:
        energy = [[x + 1 for x in row] for row in energy]
        flash_count = sum(
            check_flash(energy, row, col)
            for row in range(row_length)
            for col in range(col_length)
        )
        step += 1

    return step
