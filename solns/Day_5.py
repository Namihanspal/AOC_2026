"""Advent of Code 2026 - Day 5
https://adventofcode.com/2026/day/5

Part 1:
Part 2:
"""
from utils.aoc import read_input, read_lines

DAY = 5


def press(value, button):
    text = str(value)                     # the screen as text, e.g. 123 -> "123"

    if button == "bksp":
        # remove the last digit; if nothing is left, the screen shows 0
        shorter = text[:-1]
        if shorter == "":
            return 0
        return int(shorter)

    elif button == "oct":
        # oct(123) gives '0o173' -> drop the first 2 characters '0o'
        octal_text = oct(value)[2:]
        return int(octal_text)

    elif button.startswith("*"):
        # multiply by the number after *
        number = int(button[1:])
        return value * number

    elif button.startswith("/"):
        # divide by the number after /, rounded down
        number = int(button[1:])
        return value // number

    elif "->" in button:
        # replace every A with B
        a, b = button.split("->")
        replaced = text.replace(a, b)
        return int(replaced)

    else:
        # append the digits on the end ("0" + "3" = "03" -> int gives 3)
        joined = text + button
        return int(joined)


def part1(data: str):
    buttons = []
    for piece in data.split():           
        button = piece.strip("[]")       
        buttons.append(button)

    all_numbers = {0}   
    numbers = {0}       

    for _ in range(3):                    
        new_numbers = set()               
        for number in numbers:            
            for button in buttons:
                # press the button on number, and keep the result
                new_value = press(number, button)
                new_numbers.add(new_value)
        # add this round's numbers to everything so far
        all_numbers = all_numbers | new_numbers
        # next round starts from what we just made
        numbers = new_numbers

    return sum(all_numbers)


def part2(data: str):
    buttons = []
    for piece in data.split():
        button = piece.strip("[]")
        buttons.append(button)

    all_numbers = {0}
    numbers = {0}

    while numbers:
        new_numbers = set()
        for number in numbers:
            for button in buttons:
                new_value = press(number, button)
                if new_value > 9999:
                    new_value = number
                new_numbers.add(new_value)
        numbers = new_numbers - all_numbers
        all_numbers = all_numbers | numbers

    return sum(all_numbers)


if __name__ == "__main__":
    data = read_input(DAY)
    print(f"Day {DAY} Part 1: {part1(data)}")
    print(f"Day {DAY} Part 2: {part2(data)}")
