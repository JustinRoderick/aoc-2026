# Advent of Code 2026

One folder per language, each with its own toolchain. All of them read puzzle input from `inputs/dayNN.txt`, which git ignores.

```
inputs/     puzzle inputs (gitignored)
python/     uv project
go/         go module (to come)
rust/       cargo project (to come)
```

## Python

Needs [uv](https://docs.astral.sh/uv/).

```sh
cd python
uv run aoc 1                 # runs src/aoc/day01.py on inputs/day01.txt
uv run aoc 1 path/to/input   # runs on another input file
uv run pytest                # runs the example tests
```

To start a new day, copy `src/aoc/day01.py` to `src/aoc/dayNN.py` and `tests/test_day01.py` to `tests/test_dayNN.py`.
