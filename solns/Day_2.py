"""Advent of Code 2026 - Day 2
https://adventofcode.com/2026/day/2

Part 1: total steps the robot walks, going to the next waypoint of each colour
        in the repeating pattern roygbv (starts on r).
Part 2: rearrange the program so every move goes as far as possible, then measure it.
"""
from utils.aoc import read_input, read_lines

DAY = 2

def part1(data: str):
    colours = 'roygbv'
    current = 0
    distance = 0

    for letter in data.strip():
        target = colours.index(letter)
        steps = (target - current) % 6
        if steps == 0:
            steps = 6
        distance = distance + steps
        current = target
    return distance


def part2(data: str):
    
    order="rvbgyo"
    rearranged=""
    data=data.strip()
    for letter in order:
        count=data.count(letter)
        rearranged = rearranged+ letter*count

    return part1(rearranged)



if __name__ == "__main__":
    data = read_input(DAY)
    print(f"Day {DAY} Part 1: {part1(data)}")
    print(f"Day {DAY} Part 2: {part2(data)}")
