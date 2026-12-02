"""Create a two-part starter solution (and empty input file) for one day."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_DAY = 12

TEMPLATE = '''"""Advent of Code 2026 - Day {day}"""
from utils.aoc import read_input, read_lines

DAY = {day}


def part1(data: str):
    lines = data.splitlines()
    return None


def part2(data: str):
    lines = data.splitlines()
    return None


if __name__ == "__main__":
    data = read_input(DAY)
    print(f"Day {{DAY}} Part 1: {{part1(data)}}")
    print(f"Day {{DAY}} Part 2: {{part2(data)}}")
'''


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit() or not 1 <= int(sys.argv[1]) <= MAX_DAY:
        raise SystemExit(f"usage: new_day.py <day 1-{MAX_DAY}>")
    day = int(sys.argv[1])

    soln = ROOT / "solns" / f"Day_{day}.py"
    if soln.exists():
        print(f"exists:  {soln.relative_to(ROOT)}")
    else:
        soln.write_text(TEMPLATE.format(day=day))
        print(f"created: {soln.relative_to(ROOT)}")

    inp = ROOT / "inputs" / f"Day_{day}.txt"
    if not inp.exists():
        inp.touch()
        print(f"created: {inp.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
