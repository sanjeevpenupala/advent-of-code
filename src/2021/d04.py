Board = list[list[str]]


def parse(data: str) -> dict[int, tuple]:
    bingo_nums_raw, *board_blocks = data.split("\n\n")
    bingo_nums = bingo_nums_raw.strip().split(",")
    boards: list[Board] = []
    for board_block in board_blocks:
        board = [row.split() for row in board_block.split("\n")]
        boards.append(board)
    return {1: (bingo_nums, boards), 2: (bingo_nums, boards)}


def check_bingo(board: Board) -> bool:
    for row in board:
        if row == ["X"] * 5:
            return True
    for col_num in range(5):
        col = [row[col_num] for row in board]
        if col == ["X"] * 5:
            return True
    return False


def mark_board(board: Board, bingo_num: str) -> bool:
    for row in board:
        for idx, num in enumerate(row):
            if num == bingo_num:
                row[idx] = "X"
                return True
    return False


def part1(bingo_nums: list[str], boards: list[Board]) -> int:
    bingo_nums_iter = iter(bingo_nums.copy())
    bingo_board: Board | None = None
    bingo_num: str | None = None

    while not bingo_board:
        bingo_num = next(bingo_nums_iter)
        marked_boards = [board for board in boards if mark_board(board, bingo_num)]

        for marked_board in marked_boards:
            if check_bingo(marked_board):
                bingo_board = marked_board
                break

    sum_of_board = 0
    for row in bingo_board:
        for num in row:
            if num != "X":
                sum_of_board += int(num)

    assert bingo_num is not None  # noqa: S101
    return sum_of_board * int(bingo_num)


def part2(bingo_nums: list[str], boards: list[Board]) -> int:
    bingo_nums_iter = iter(bingo_nums.copy())
    bingo_board: Board | None = None
    bingo_num: str | None = None

    while not bingo_board:
        bingo_num = next(bingo_nums_iter)
        marked_boards = [board for board in boards if mark_board(board, bingo_num)]

        for marked_board in marked_boards:
            if check_bingo(marked_board):
                if len(boards) > 1:
                    boards.remove(marked_board)
                else:
                    bingo_board = marked_board
                    break

    sum_of_board = 0
    for row in bingo_board:
        for num in row:
            if num != "X":
                sum_of_board += int(num)

    assert bingo_num is not None  # noqa: S101
    return sum_of_board * int(bingo_num)
