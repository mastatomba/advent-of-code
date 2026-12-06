from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / '../../resources/input/2026/day04/input_story_2.txt'
#file_path = BASE_DIR / '../../resources/input/2026/day04/input.txt'

def get_min_instruction_length(line: str):

    print(line)

    for i in range(len(line)):
        instruction = line[0:(i+1)]
        if (check_instruction(line, instruction)):
            print(f"FOUND! instruction:{instruction}, length:{i+1}")
            return i+1;

    return len(line)

def check_instruction(line: str, instruction: str):
    # print(f" ins:{instruction}")
    if ("?" in instruction):
        colors = ['r','o','y','g','b','v']
        variants = [instruction.replace("?", color, 1) for color in colors]
        for variant in variants:
            if (check_instruction(line, variant)):
                return True
    else:
        return check_exact_instruction(line, instruction)
    return False

def check_exact_instruction(line: str, instruction: str):
    while (len(instruction) < len(line)):
        instruction += instruction
    return matches(line, instruction[0:len(line)])

def matches(a, b):
    return len(a) == len(b) and all(
        x == "?" or x == y for x, y in zip(a, b)
    )

with open(file_path, 'r') as file:
    lines = file.readlines()

result_1 = 0

for line in lines:
    line = line.rstrip('\n')
    result_1 += get_min_instruction_length(line)

print(f"Part 1: {result_1}")

result_2 = 0

combined = ""
for line in lines:
    line = line.rstrip('\n')
    combined += line

result_2 += get_min_instruction_length(combined)

print(f"Part 2: {result_2}")
