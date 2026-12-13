# Advent of Code

My Advent of Code solutions in Python, one year per folder, plus a small runner that downloads input, tests against examples and submits answers.

This README is for future me, opening the repo each December having forgotten how it works.

## Yearly start checklist

Do these once, before day 1.

1. New machine only: install [uv](https://docs.astral.sh/uv/getting-started/installation/), then Poe the Poet as a global tool:

   ```bash
   uv tool install poethepoet
   ```

2. Run setup. It syncs dependencies, creates `.env` from `.env.example` if missing, and installs the git hooks.

   ```bash
   poe setup
   ```

3. Refresh the AoC session token in `.env` (it expires, and last year's will not work):
   1. Log in at [adventofcode.com](https://adventofcode.com).
   2. Open DevTools > Application > Cookies > `https://adventofcode.com`.
   3. Copy the `session` value into `.env` as `AOC_SESSION=...`.
4. Check that `OPENROUTER_API_KEY` in `.env` still works, and that the free model in `scripts/extract_examples.py` (`MODEL`) still exists at [openrouter.ai/models?q=free](https://openrouter.ai/models?q=free). Free models come and go; pick one that lists "structured outputs".
5. Move to the newest Python (check [python.org/downloads](https://www.python.org/downloads/)). Replace `3.15` with the new version in both places, then confirm `poe test -y 2025 -d 1` still passes:

   ```bash
   uv python pin 3.15
   ```

   Also set `requires-python = ">=3.15"` in `pyproject.toml`. Ruff and ty read it to know which syntax is allowed.

6. Bump the git hook versions:

   ```bash
   uv run prek update
   ```

Expected result: `poe run -y 2025 -d 1` prints both answers for 2025 day 1.

## Daily loop

Puzzles unlock at midnight US Eastern (11 PM Central). Year and day default to today's date in Eastern time, so during December you rarely pass them.

1. Generate the files for today:

   ```bash
   poe gen
   ```

   This creates `src/YYYY/dDD.py` and `tests/YYYY/dDD.json`, and asks an LLM to copy the puzzle's examples into the JSON. If that fails, the JSON is an empty template: paste the example and answers in yourself. Generating before midnight Eastern? Pass the day: `poe gen -d 5`.

2. Run `poe utils` to see the shared helpers you already have, then write `parse`, `part1` and `part2` in `src/YYYY/dDD.py` (see [Solution file contract](#solution-file-contract)).
3. Test against the examples (`-p 1` or `-p 2` for one part):

   ```bash
   poe test -p 1
   ```

4. Run on your real input:

   ```bash
   poe run
   ```

5. Submit. It sends the first unsolved part (part 1, then part 2 once part 1 is accepted):

   ```bash
   poe submit
   ```

   Force a part with `poe submit 2`.

6. Commit. Messages must follow [Conventional Commits](https://www.conventionalcommits.org/) (a hook checks):
   - Part 1 only: `feat: 2025 day 09 part 1`
   - Both parts: `feat: done with 2025 day 09!`

   A part 2 stub still has an unused argument, which fails ruff. For a part 1 commit, skip that one hook: `SKIP=ruff-check git commit -m "feat: 2025 day 09 part 1"`.

## Commands

List every task with `poe`. Add `--help` after a task name for its options. Bare `poe` runs each task inside the project's uv environment (it sees `uv.lock` and wraps the task in `uv run`), so you never type `uv run`.

| Command                            | What it does                                                      |
| ---------------------------------- | ----------------------------------------------------------------- |
| `poe setup`                        | Install deps, create `.env`, install git hooks                    |
| `poe gen [-y Y] [-d D]`            | Create solution and test files; `-d 1 5` makes days 1 through 5   |
| `poe extract [-y Y] [-d D]`        | Re-run LLM example extraction for an existing day                 |
| `poe test [-y Y] [-d D] [-p 1\|2]` | Run the examples in `tests/YYYY/dDD.json`; no input download      |
| `poe run [-y Y] [-d D]`            | Run both parts on your real input, with timings                   |
| `poe submit [1\|2] [-y Y] [-d D]`  | Submit the first unsolved part, or the part you name              |
| `poe lint`                         | Ruff lint with autofix                                            |
| `poe fmt`                          | Ruff format                                                       |
| `poe types`                        | Type check with ty                                                |
| `poe check`                        | Lint, format, then type check                                     |
| `poe utils`                        | List the shared helpers in `src/utils.py` with one-line summaries |
| `poe hooks`                        | Run every git hook on every file                                  |

Tasks live in `pyproject.toml` under `[tool.poe.tasks.*]` ([Poe the Poet](https://poethepoet.natn.io/)). uv has no task runner of its own yet; [astral-sh/uv#5903](https://github.com/astral-sh/uv/issues/5903) tracks it. If it ships, the tasks can move.

## Solution file contract

Each `src/YYYY/dDD.py` defines three functions:

| Function       | Receives                                           | Returns                                                     |
| -------------- | -------------------------------------------------- | ----------------------------------------------------------- |
| `parse(data)`  | The raw input as a string                          | `{1: (args...), 2: (args...)}`, the arguments for each part |
| `part1(*args)` | The tuple `parse` returned under key `1`, unpacked | The answer                                                  |
| `part2(*args)` | The tuple under key `2`, unpacked                  | The answer                                                  |

Rename the template's generic parameters to what they hold. For how to pick names, see [docs/naming.md](docs/naming.md).

Example:

```python
def parse(data: str) -> dict[int, tuple]:
    grid = [list(line) for line in data.splitlines()]
    return {1: (grid,), 2: (grid, 50)}


def part1(grid: list[list[str]]) -> int: ...


def part2(grid: list[list[str]], steps: int) -> int: ...
```

## Shared helpers

`src/utils.py` holds helpers shared across days, grouped under `# --- Topic ---` headers. `poe utils` prints them all; `src/type_defs.py` holds shared type aliases.

When to move code into utils:

- **Second use:** write a helper in the day's file first. The second time a puzzle needs it, move it to `src/utils.py` and import it in both days.
- **Exception:** well-known AoC building blocks (grid neighbors, parsing all ints from a line, BFS, union-find) can go in utils on first use.
- **When you move one:** put it under the right section header, give it type hints and a one-line docstring (that line is what `poe utils` shows), and run `poe test` on every day that imports it.

Changing a helper can break older days that use it: check `grep -rn "<name>" src/` first.

## Test file format

`tests/YYYY/dDD.json` is a list of examples. Answers are strings. An empty string skips that part.

```json
[
  {
    "example": "1,2,3",
    "part1": "6",
    "part2": ""
  }
]
```

## Repo layout

```text
src/
  main.py          runner behind poe run, test and submit
  utils.py         shared helpers
  type_defs.py     shared type aliases
  YYYY/dDD.py      solutions
tests/
  test.py          example test runner
  YYYY/dDD.json    examples and expected answers
scripts/
  generate.py          behind poe gen
  extract_examples.py  behind poe extract (OpenRouter call)
  list_utils.py        behind poe utils
docs/
  naming.md        how to name variables
templates/         starting files that gen copies
prek.toml          git hooks
pyproject.toml     deps, ruff config, poe tasks
```

Real puzzle inputs are not in the repo: [advent-of-code-data](https://github.com/wimglenn/advent-of-code-data) downloads and caches them under `~/.config/aocd/`.

## Code quality

Three Astral tools check every file, in every year:

| Tool | Job                                               | Run by hand           |
| ---- | ------------------------------------------------- | --------------------- |
| ruff | Lint and format                                   | `poe lint`, `poe fmt` |
| ty   | Type check                                        | `poe types`           |
| prek | Runs both (and more) as git hooks on every commit | `poe hooks`           |

`poe check` runs lint, format and type check in one go.

### Ruff: every rule on, exceptions listed

`pyproject.toml` turns on every ruff rule (`select = ["ALL"]`), then turns rules off one at a time. Each ignore has a comment saying why, and falls into one of three groups:

- **Clashes with the formatter:** the 13 rules [ruff's docs](https://docs.astral.sh/ruff/formatter/#conflicting-lint-rules) say to turn off when using `ruff format` (`W191`, `E111`, `Q000`, `COM812` and others). `ruff format` already handles what they check, and leaving them on lets the two tools disagree.
- **Doesn't fit an AoC repo:** `T201` (print is the output), `PLR2004` (puzzle constants are magic numbers), `CPY001` (no license headers), `INP001` (year folders are namespace packages on purpose), `TD002`/`TD003`/`FIX002` (TODOs with no author or ticket are fine here).
- **Doesn't pay off for scripts:** `TC001`/`TC003`. Since Python 3.14, type hints are evaluated lazily, so moving typing-only imports behind `if TYPE_CHECKING:` saves only microseconds.

Docstrings are required only in `src/utils.py` and `src/type_defs.py`, because `poe utils` prints them. Solutions, the template and the tooling scripts skip them (`per-file-ignores`).

To add an exception: put the rule in `ignore` (or `per-file-ignores` if it applies to only some files) with a comment saying why. For one line, use `# noqa: <code>` instead.

### ty

ty uses the project's dependencies from `pyproject.toml`. Its hook checks the whole project on every commit, not only changed files, because a change in one file can break another.

### Git hooks

[prek](https://prek.j178.dev) runs the hooks in `prek.toml` on every commit: file hygiene checks, gitleaks (blocks committed secrets), typos, markdownlint, prettier, taplo, ruff, ty, and a Conventional Commits check on the message.

To skip one hook for one commit (for example, a part 1 commit whose part 2 stub has an unused argument):

```bash
SKIP=ruff-check git commit -m "feat: 2026 day 01 part 1"
```
