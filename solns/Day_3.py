"""Advent of Code 2026 - Day 3
https://adventofcode.com/2026/day/3

Part 1: count squares (grid-aligned, any size) whose four corners are all trees (#).
Part 2: same, but squares may be rotated (any angle).
"""
import numpy as np

from utils.aoc import read_input, read_lines

DAY = 3


def part1(data: str):
    # Create numpy 2d array
    grid = np.array([list(line) for line in data.splitlines()])

    # Flag True/False based on '#'
    trees = grid == "#"

    rows, cols = trees.shape
    total = 0

    for r in range(rows):                       
        for c in range(cols):
            if not trees[r, c]:                 
                continue
            s = 1                               
            while r + s < rows and c + s < cols:    
                top_left     = trees[r, c]
                top_right    = trees[r, c + s]
                bottom_left  = trees[r + s, c]
                bottom_right = trees[r + s, c + s]
                if top_left and top_right and bottom_left and bottom_right:
                    total += 1
                s += 1

    return total


def part2(data: str):
    # Create numpy 2d array
    grid = np.array([list(line) for line in data.splitlines()])

    # Flag True/False based on '#'
    trees = grid == "#"

    rows, cols = trees.shape
    trees = trees.tolist()      # plain Python lists: much faster for looking up one cell at a time
    total = 0

    # Every square (tilted or not) fits inside an upright box of size k.
    # Its corners sit one on each side of the box, all shifted round by t.
    for r in range(rows):                       # box's top-left row
        for c in range(cols):                   # box's top-left column
            k = 1
            while r + k < rows and c + k < cols:    # box size; stop when the box goes off the grid
                for t in range(k):                  # shift: t = 0 is the upright Part 1 square
                    top    = trees[r][c + t]
                    right  = trees[r + t][c + k]
                    bottom = trees[r + k][c + k - t]
                    left   = trees[r + k - t][c]
                    if top and right and bottom and left:
                        total += 1
                k += 1

    return total


if __name__ == "__main__":
    data = read_input(DAY)
    print(f"Day {DAY} Part 1: {part1(data)}")
    print(f"Day {DAY} Part 2: {part2(data)}")
