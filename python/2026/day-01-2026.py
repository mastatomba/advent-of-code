from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
#file_path = BASE_DIR / '../../resources/input/2026/day01/input_story.txt'
file_path = BASE_DIR / '../../resources/input/2026/day01/input.txt'

with open(file_path, 'r') as file:
    lines = file.readlines()

container_ids = [int(x) for x in lines]

top_3 = Counter(container_ids).most_common(3)
result_1 = top_3[0][0] * top_3[1][0] * top_3[2][0]

print(f"Part 1: {result_1}")

least_3 = Counter(container_ids).most_common()[:-4:-1]
result_2 = least_3[0][0] * least_3[1][0] * least_3[2][0]

print(f"Part 2: {result_2}")
