# Naming variables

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

## Self-test

Read the line out loud. `math.prod(container_id for container_id, _count in top_three)` sounds like the puzzle's question; `math.prod(ele[0] for ele in ...)` does not. If a line doesn't read like the puzzle, rename something.
