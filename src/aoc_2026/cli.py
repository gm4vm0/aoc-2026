import argparse
import importlib
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="aoc", description="Run an Advent of Code 2026 solution"
    )
    parser.add_argument("day", type=int, help="day number (1-12)")
    parser.add_argument(
        "-t", "--test", help="run with test inputs", action="store_true"
    )
    args = parser.parse_args()

    module = importlib.import_module(f"aoc_2026.solutions.day_{args.day:02d}")
    data = (
        Path(f"inputs/day_{args.day:02d}_test.txt").read_text()
        if args.test
        else Path(f"inputs/day_{args.day:02d}.txt").read_text()
    )

    print(f"Day {args.day:02d}")
    print(f"  part 1: {module.part_one(data)}")
    print(f"  part 2: {module.part_two(data)}")
