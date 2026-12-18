"""Advent of Code 2026 - Day 4
https://adventofcode.com/2026/day/4

Part 1: for each barcode, the shortest pattern that (repeated) matches every known colour; add them up.
Part 2:
"""
from utils.aoc import read_input, read_lines

DAY = 4


def works(barcode: str, p: int) -> bool:
    """Can a pattern of length p, repeated, produce this barcode?

    Position i gets pattern[i % p], so all positions with the same i % p
    must be the same colour. '?' can be anything, so we ignore it.
    """
    colour_for_slot = {}                     
    for i, colour in enumerate(barcode):
        if colour == "?":                    
            continue
        slot = i % p                         
        if slot in colour_for_slot and colour_for_slot[slot] != colour:
            return False                     
        colour_for_slot[slot] = colour
    return True


def explain(barcode: str) -> None:
    """Print the barcode in rows of width p, for p = 1, 2, 3, ... until one works."""
    p = 1
    while True:
        print(f"p = {p}:")
        for start in range(0, len(barcode), p):
            print("   ", " ".join(barcode[start:start + p]))
        if works(barcode, p):
            print(f"  -> every column has at most one known colour, so {p} works\n")
            return
        print("  -> some column has two different colours, so try a longer pattern\n")
        p += 1


def part1(data: str):
    lines = data.splitlines()
    total = 0

    for barcode in lines:
        p = 1
        while not works(barcode, p):
            p += 1
        total =  total + p          # p is the fewest instructions for this barcode

    return total


def part2(data: str):
    lines = data.splitlines()
    barcode="".join(lines)

    p = 1
    while not works(barcode, p):
        p += 1

    return p

if __name__ == "__main__":
    data = read_input(DAY)
    print(f"Day {DAY} Part 1: {part1(data)}")
    print(f"Day {DAY} Part 2: {part2(data)}")
