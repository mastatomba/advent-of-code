from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
# file_path = BASE_DIR / '../../resources/input/2026/day05/input_story.txt'
file_path = BASE_DIR / '../../resources/input/2026/day05/input.txt'

def calc_output(value: int, command: str) -> int:
    # print(f"calc_output: value={value}, command={command}")
    if command.isdigit():
        if value == 0:
            return int(command)
        else:
            return int(f"{value}{command}")
    elif command.startswith("*"):
        multiplier = int(command[1:])
        return value * multiplier
    elif command.startswith("/"):
        divisor = int(command[1:])
        return value // divisor
    elif "->" in command:
        a, b = command.split("->")
        return int(str(value).replace(a, b))
    elif command == "oct":
        return int(oct(value)[2:])
    elif command == "bksp":
        return value // 10
    else:
        raise ValueError(f"Unknown command: {command}")

def calc_output_capped(value: int, command: str) -> int:
    result = calc_output(value, command)
    if result > 9999:
        return value
    return result

with open(file_path, 'r') as file:
    lines = file.readlines()

commands = lines[0].split(" ")
numbers = {0}

for i in range(len(commands)):
    number = 0
    number = calc_output(number, commands[i][1:-1])
    numbers.add(number)
    for j in range(len(commands)):
        number2 = number
        number2 = calc_output(number2, commands[j][1:-1])
        numbers.add(number2)
        for k in range(len(commands)):
            number3 = number2
            number3 = calc_output(number3, commands[k][1:-1])
            numbers.add(number3)

result_1 = 0
for number in numbers:
    result_1 += number

print(f"Part 1: {result_1}")

numbers = {0}
running = True
depth = 0
while running and depth < 500:
    added = False
    for number in list(numbers):
        for command in commands:
            new_number = calc_output_capped(number, command[1:-1])
            if new_number not in numbers:
                numbers.add(new_number)
                added = True
    if not added:
        running = False
    depth += 1

result_2 = 0
for number in numbers:
    result_2 += number

print(f"Part 2: {result_2}")
