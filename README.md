# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com), all years in one repository
(`y2024/`, `y2025/`, …), with a small framework that creates new days, downloads the
puzzle input, asks for the examples and checks the answers.

## Setup

```sh
git clone <repo-url> AdventOfCode && cd AdventOfCode
python -m venv .venv && source .venv/bin/activate   # fish: source .venv/bin/activate.fish
pip install -e '.[dev]'
```

All puzzle data (inputs, examples, answers) is in the repository, but only encrypted
(`vault/`, see below), so after cloning every solution runs right away. Downloading the
input of a new day needs your session token:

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
Running a day first checks the examples; only if they match, the real input is solved.
If a part has no example yet, you are asked to paste it (end with Ctrl-D on an empty
line) and to enter its expected answer. Empty input skips; you are then asked whether the
part has no example at all, which is remembered so you aren't asked again; part 2 is asked once part 1
is solved and can reuse the example inputs of part 1.
If the answer is not known yet, you are asked whether it was correct: correct answers
are stored in `output_N.txt`, wrong ones in `error_history_N.txt` so they are
recognised next time.

## Data

`data/<year>/dayNN/` is a plain-text working copy (gitignored):

| File | Content |
|---|---|
| `input.txt` | puzzle input, downloaded |
| `example_input_<part>_<n>.txt`, `example_output_<part>_<n>.txt` | example and its expected answer, entered by hand |
| `no_example_N.txt` | marker: part N has no example, don't ask |
| `output_N.txt` | accepted answer of part N |
| `error_history_N.txt` | answers marked wrong |

Every day is also stored in `vault/<year>/dayNN.bin` (committed): the files of the day,
compressed and encrypted. Missing local files are restored from it automatically, and
every change (download, new example, answer) updates it, so just commit `vault/`.
Files edited by hand in `data/` are picked up the next time the day runs (local files win).
A deleted file would be restored from the vault, so to remove one (e.g. a wrong
example or a `no_example_N.txt` marker), **empty** it instead: empty files are dropped
from the vault the next time the day runs.

The key defaults to `User3318` (override with `AOC_DATA_KEY`). It is public, so this keeps
the data out of plain sight on GitHub but is not real secrecy. Encryption is deterministic:
unchanged data gives identical vault files.

Set `AOC_DATA_DIR` / `AOC_VAULT_DIR` to keep the data elsewhere, `AOC_USER_AGENT` to change
the user agent sent to adventofcode.com.
