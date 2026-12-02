"""Small helpers shared by every day's solution."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def input_path(day: int) -> Path:
    return ROOT / "inputs" / f"Day_{day}.txt"


def read_input(day: int) -> str:
    path = input_path(day)
    if not path.exists():
        raise SystemExit(f"Missing input: {path.relative_to(ROOT)} (paste your puzzle input there)")
    return path.read_text().rstrip("\n")


def read_lines(day: int) -> list[str]:
    return read_input(day).splitlines()


def read_grid(day: int) -> list[list[str]]:
    return [list(line) for line in read_lines(day)]


def read_ints(day: int) -> list[int]:
    return [int(x) for x in read_input(day).split()]
