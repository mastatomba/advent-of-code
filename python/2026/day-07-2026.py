from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / '../../resources/input/2026/day07/input_story.txt'
# file_path = BASE_DIR / '../../resources/input/2026/day07/input.txt'

class Pos:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Pos(x={self.x}, y={self.y})"
    
    def get_key(self):
        return f"{self.x}_{self.y}"

def get_pos(instructions, location):
    instruction = instructions.get(location)
    # print(instruction)
    if ("is at " in instruction):
        # Example: is at 9960,13817
        pos = instruction[6:].split(',')
        return Pos(int(pos[0]),int(pos[1]))
    elif ("is between " in instruction):
        # Example: is between E and B
        splits = instruction.split()
        pos1 = get_pos(instructions, splits[2])
        pos2 = get_pos(instructions, splits[4])
        return Pos(((pos1.x + pos2.x) // 2), ((pos1.y + pos2.y) // 2))
    else:
        # Example: is -91,+60 from D
        splits = instruction.split()
        pos = splits[1].split(',')
        pos1 = Pos(int(pos[0]),int(pos[1]))
        pos2 = get_pos(instructions, splits[3])
        return Pos(pos2.x + pos1.x, pos2.y + pos1.y)

with open(file_path, 'r') as file:
    lines = file.readlines()

instructions = {}

for line in lines:
    line = line.rstrip('\n')
    splits = line.split()
    instructions[splits[0]] = line[(len(splits[0])+1):]

pos = get_pos(instructions, "SHOVEL")

print(f"Part 1: {pos.x},{pos.y}")

pos = get_pos(instructions, "X")

print(f"Part 2: {pos.x},{pos.y}")
