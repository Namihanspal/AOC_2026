"""Advent of Code 2026 - Day 1: Dusty Shed
https://adventofcode.com/2026/day/1

Part 1: multiply together the three most common IDs in the list.
"""
from utils.aoc import read_input, read_lines
import math
import pandas as pd

DAY = 1


#1. Read the text file as pandas

#2. Group by that column and order descending and get the first 5 rows


def part1(data: str):

    #1. Read the dataframe
    lines = data.splitlines()
    df=pd.Series(lines).astype(int)
    top3=df.value_counts().head(3)
    ans=math.prod(top3.index)

    return ans

def part2(data: str):
    lines = data.splitlines()
    df=pd.Series(lines).astype(int)
    ans=math.prod(df.value_counts().tail(3).index)
    return ans


if __name__ == "__main__":
    data = read_input(DAY)
    print(f"Day {DAY} Part 1: {part1(data)}")
    print(f"Day {DAY} Part 2: {part2(data)}")
