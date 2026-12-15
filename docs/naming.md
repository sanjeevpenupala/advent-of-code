# Naming variables and functions

How to name things in a solution so that future you can read it. Read the puzzle first; most good names come straight from it.

## The rules

1. **Use the puzzle's words.** Underline the nouns in the puzzle (containers, elves, crates, beams) and name things after them. Avoid names that fit any puzzle: `data`, `nums`, `arr`, `result`, `temp`.
2. **Name it for what it is right now.** Raw text is a `line`; after `int()` it is a `container_id`. When a value changes form, it gets a new name. Ruff enforces part of this: `PLW2901` flags reassigning a loop variable, as in `for line in lines: line = line.strip()`.
3. **Loop variable = singular of the collection.** `for container_id in container_ids`, `for elf in elves`, `for row in grid`.
4. **Unpack pairs instead of indexing.** `for value, count in pairs` beats `pair[0]` and `pair[1]`. Name the half you ignore `_` or `_count`.
5. **Let the name show the shape** (see the table below).
6. **Length follows scope.** A name used inside one line can be short (`n`, `i`). A name used across a function gets the full name. Never reuse a built-in's name: `id`, `list`, `sum`, `max`, `min`, `input`, `type`, `map`, `set` (ruff's `A` rules flag these).

## Shapes

| Shape         | Pattern                    | Example                         |
| ------------- | -------------------------- | ------------------------------- |
| One thing     | singular noun              | `crate`, `container_id`         |
| Collection    | plural noun                | `crates`, `container_ids`       |
| How many      | `x_count`                  | `crate_count`                   |
| Yes/no        | `is_x`, `has_x`            | `is_safe`, `has_key`            |
| Lookup table  | `x_to_y`                   | `id_to_count`, `name_to_monkey` |
| Grid position | `row`, `col` (or `x`, `y`) | `grid[row][col]`                |

A count needs the `_count` suffix to tell it apart from the collection: `crates = 412` reads like a list, and `for crate in crates` would crash. Pick `x_count` over `num_x` and use it everywhere; `x_count` sorts next to `x` in autocomplete.

## Short names that are fine in one or two lines

| Name     | Meaning            | Example                           |
| -------- | ------------------ | --------------------------------- |
| `n`      | a number           | `[n * n for n in numbers]`        |
| `i`, `j` | index positions    | `for i, line in enumerate(lines)` |
| `x`, `y` | coordinates        | `for x, y in points`              |
| `k`, `v` | dict key and value | `{k: v for k, v in pairs}`        |
| `_`      | a value you ignore | `for _ in range(3)`               |

Once a value lives beyond a line or two, give it the full name.

## Worked example: 2026 day 1

The puzzle: containers are labeled with ID numbers; multiply the three most common IDs.

Before:

```python
def parse(data: str) -> dict[int, tuple]:
    ids = [int(id) for id in data.strip().splitlines()]
    return {1: (ids,), 2: (ids,)}


def part1(ids: list[int]) -> int:
    return math.prod(ele[0] for ele in Counter(ids).most_common(3))
```

After:

```python
def parse(data: str) -> dict[int, tuple]:
    container_ids = [int(line) for line in data.strip().splitlines()]
    return {1: (container_ids,), 2: (container_ids,)}


def part1(container_ids: list[int]) -> int:
    top_three = Counter(container_ids).most_common(3)
    return math.prod(container_id for container_id, _count in top_three)
```

| Was             | Now                    | Rule                                                                      |
| --------------- | ---------------------- | ------------------------------------------------------------------------- |
| `for id in ...` | `for line in ...`      | 2 and 6: it is a line of text at that point, and `id` is a built-in       |
| `ids`           | `container_ids`        | 1: the puzzle's word                                                      |
| `ele[0]`        | `container_id, _count` | 4: unpack the `(value, count)` pair                                       |
| (none)          | `top_three`            | Naming the middle step lets the return line read like the puzzle sentence |

## Naming functions

Variable rules 1, 2 and 6 apply to functions too: use the puzzle's words, name the result for what it is, no built-in names. Functions add five rules.

1. **Name it for what it does, or for what it returns.** A function that does work is a verb phrase: `parse`, `count_squares_from`. A function that only hands back a value can be a noun, as the standard library does with `len` and `sorted`.
2. **A yes/no function is a question.** `is_square(...)`, `has_tree(...)`, `can_move(...)`, `should_stop(...)`. Then `if is_square(...)` reads like English, same as the `is_x` variables. Ask it positively: `is_open` beats `is_not_blocked`, because `if not is_not_blocked(...)` is a double negative.
3. **Pick a specific verb.** `check`, `handle`, `process` and `do` don't say what comes back. `count_` returns a number, `find_` returns a thing (or `None`), `is_` returns a bool. Save `get_` for lookups, as in `dict.get`.
4. **If the name needs "and", split the function.** The name should describe everything the function does. `parse_and_count` is two functions. The exception is one operation that happens to need two words, like `get_or_create` or `find_and_replace`.
5. **One verb per idea.** If `find_start` finds things, don't write `get_end` and `locate_exit` for the same kind of work.

Parameters are variables, so the variable rules cover them.

### Worked example: 2026 day 3

The puzzle: a map of trees; count the grid-aligned squares with a tree on all four corners.

Before:

```python
def check_square(tree_map: list[str]) -> bool:
    pass


def part1(tree_map: list[str]) -> None:
    square_count = 0
    for row_idx, row in enumerate(tree_map):
        for col_idx, col in enumerate(row):
            if col == "#":
                square_count += check_square(tree_map)
```

After:

```python
TREE = "#"


def count_squares_from(tree_map: list[str], row: int, col: int) -> int:
    """Count squares whose top-left corner is the tree at (row, col)."""


def part1(tree_map: list[str]) -> int:
    square_count = 0
    for row, line in enumerate(tree_map):
        for col, cell in enumerate(line):
            if cell == TREE:
                square_count += count_squares_from(tree_map, row, col)
    return square_count
```

| Was                 | Now                                      | Rule                                                                      |
| ------------------- | ---------------------------------------- | ------------------------------------------------------------------------- |
| `check_square(...)` | `count_squares_from(tree_map, row, col)` | Functions 3: `check` doesn't say what comes back; the caller adds a count |
| `col` (a character) | `cell`                                   | Variables 2: it holds `#` or `.`, not a column                            |
| `row_idx, row`      | `row, line`                              | Variables 5: `row` and `col` are grid positions (shapes table)            |
| `"#"`               | `TREE`                                   | Variables 1: the puzzle's word                                            |

Sources: [PEP 8](https://peps.python.org/pep-0008/#function-and-variable-names) (case only), [Google Python Style Guide 3.15 and 3.16](https://google.github.io/styleguide/pyguide.html#316-naming), Clean Code ch. 2 and 3, Code Complete 2 section 7.3.

## Self-test

Read the line out loud. `math.prod(container_id for container_id, _count in top_three)` sounds like the puzzle's question; `math.prod(ele[0] for ele in ...)` does not. If a line doesn't read like the puzzle, rename something.
