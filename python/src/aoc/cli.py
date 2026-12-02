import argparse
import importlib
import time
from pathlib import Path

INPUTS = Path(__file__).resolve().parents[3] / "inputs"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an Advent of Code solution.")
    parser.add_argument("day", type=int)
    parser.add_argument("input", nargs="?", type=Path, help="defaults to inputs/dayNN.txt")
    args = parser.parse_args()

    solution = importlib.import_module(f"aoc.day{args.day:02d}")
    data = (args.input or INPUTS / f"day{args.day:02d}.txt").read_text()

    for part in (solution.part1, solution.part2):
        start = time.perf_counter()
        answer = part(data)
        elapsed = (time.perf_counter() - start) * 1000
        print(f"{part.__name__}: {answer}  ({elapsed:.1f} ms)")
