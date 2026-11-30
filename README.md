# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com), all years in one repository
(`y2024/`, `y2025/`, …), with a small framework that creates new days, downloads the
puzzle input and examples and checks the answers.

## Setup

```sh
git clone <repo-url> AdventOfCode && cd AdventOfCode
python -m venv .venv && source .venv/bin/activate   # fish: source .venv/bin/activate.fish
pip install -e '.[dev]'
```

Puzzle inputs and examples are not part of the repository (Advent of Code asks not
to redistribute them). They are downloaded with your session token:

1. Log in on adventofcode.com and copy the value of the `session` cookie
   (browser dev tools → Storage/Application → Cookies).
2. Store it: `mkdir -p ~/.config/aoc && echo '<token>' > ~/.config/aoc/session`
   (or export `AOC_SESSION=<token>`).

## Usage

```sh
aoc              # today's puzzle (in December); creates the day if needed
aoc 2026 3       # run day 3 of 2026; creates y2026/day03.py + data if needed
aoc 2025         # run all days of 2025
pytest           # check all solutions (examples + accepted answers)
pytest -k 2024   # only 2024;  pytest -k day05  → day 5 of every year
```

`python -m aoc …` works the same way without the `aoc` command.

A solution file defines `solve_part_1(input_str, is_example_input) -> str` and
`solve_part_2(...)`; return `NotImplemented` for parts that are not done yet.
Running a day first checks the example; only if it matches, the real input is solved.
If the answer is not known yet, you are asked whether it was correct: correct answers
are stored in `output_N.txt`, wrong ones in `error_history_N.txt` so they are
recognised next time.

## Data

`data/<year>/dayNN/`:

| File | Content | In git |
|---|---|---|
| `output_N.txt` | accepted answer of part N | yes |
| `input.txt` | puzzle input, downloaded | no |
| `example_input_N.txt`, `example_output_N.txt` | example and its expected answer, extracted from the puzzle page | no |
| `error_history_N.txt` | answers marked wrong | no |

The puzzle page itself is only read in memory, not saved. The example extraction is a
heuristic (first code block of the part, last highlighted `<code><em>` value); if it picks
the wrong thing, just edit the file, existing files are never overwritten. Part 2's
example becomes available after part 1 is solved. Without example data the example
check is skipped.

Set `AOC_DATA_DIR` to keep the data elsewhere, `AOC_USER_AGENT` to change the user agent
sent to adventofcode.com.
