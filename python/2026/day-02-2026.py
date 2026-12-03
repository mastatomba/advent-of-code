from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
#file_path = BASE_DIR / '../../resources/input/2026/day02/input_story.txt'
file_path = BASE_DIR / '../../resources/input/2026/day02/input.txt'

def calculate_distance(from_color: str, to_color: str) -> int:
    if (from_color == to_color):
        return 6
    pattern = 'roygbv'
    from_index = pattern.index(from_color)
    to_index = pattern.index(to_color)
    if to_index >= from_index:
        return to_index - from_index
    else:
        return len(pattern) - from_index + to_index

with open(file_path, 'r') as file:
    lines = file.readlines()

char_array = list(lines[0].rstrip('\n'))

total_distance = 0
initial_color = 'r'

for i in range(len(char_array)):
    total_distance += calculate_distance(initial_color, char_array[i])
    initial_color = char_array[i]

print(f"Part 1: {total_distance}")

total_distance = 0
initial_color = 'r'
color_counts = Counter(char_array)
phase2_array = ['r', 'v', 'b', 'g', 'y', 'o']

for color in phase2_array:
    count = color_counts[color]
    if (count == 0):
        continue
    total_distance += calculate_distance(initial_color, color)
    total_distance += (count-1) * 6
    initial_color = color

print(f"Part 2: {total_distance}")