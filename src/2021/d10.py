open_list, close_list = ["(", "[", "{", "<"], [")", "]", "}", ">"]


def parse(data: str) -> dict[int, tuple]:
    chunks = data.splitlines()
    return {1: (chunks,), 2: (chunks,)}


def part1(chunks: list[str]) -> int:
    points = {")": 3, "]": 57, "}": 1197, ">": 25137}

    chunk_map = dict(zip(close_list, open_list, strict=False))
    corrupt_chars: list[str] = []

    for chunk in chunks:
        stack: list[str] = []
        for char in chunk:
            if char in open_list:
                stack.append(char)
            elif char in close_list:
                if chunk_map[char] == stack[-1]:
                    stack.pop()
                else:
                    corrupt_chars.append(char)
                    break

    return sum(points[corrupt_char] for corrupt_char in corrupt_chars)


def part2(chunks: list[str]) -> int:  # noqa: C901
    def chunk_score(chunk: list[str]) -> int:
        points = {")": 1, "]": 2, "}": 3, ">": 4}
        return sum((5**idx) * points[char] for idx, char in enumerate(chunk))

    chunk_map = dict(zip(close_list, open_list, strict=False))
    reverse_chunk_map = dict(zip(open_list, close_list, strict=False))
    incomplete_chunks: list[str] = []

    # Remove corrupted lines
    for chunk in chunks:
        stack: list[str] = []
        incomplete_chunks.append(chunk)
        for char in chunk:
            if char in open_list:
                stack.append(char)
            elif char in close_list:
                if chunk_map[char] == stack[-1]:
                    stack.pop()
                else:
                    incomplete_chunks.pop()
                    break

    # Get scores of all completed chunks
    chunk_scores: list[int] = []
    for i_chunk in incomplete_chunks:
        stack: list[str] = []
        for char in i_chunk:
            if char in open_list:
                stack.append(char)
            elif char in close_list and chunk_map[char] == stack[-1]:
                stack.pop()
        complete_chunk = [reverse_chunk_map[char] for char in stack]
        chunk_scores.append(chunk_score(complete_chunk))

    return sorted(chunk_scores)[len(chunk_scores) // 2]
