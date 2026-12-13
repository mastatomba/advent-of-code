from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / '../../resources/input/2026/day08/input_story.txt'
# file_path = BASE_DIR / '../../resources/input/2026/day08/input.txt'

with open(file_path, 'r') as file:
    lines = file.readlines()

seed = lines[0][6:-1]
pw_start = (int)(lines[1][16:-1])
pw_length = (int)(lines[2][17:])

done = False
n = 0
while not done:
    n += 1
    i = n - 1
    j = n - 1 + n
    s = seed[i:j]
    seed += s[::-1]
    # print(f"n={n}, seed={seed}")
    if (len(seed) > (pw_start + pw_length)):
        done = True

password = seed[(pw_start - 1):(pw_start + pw_length - 1)]

print(f"Part 1: {password}")
