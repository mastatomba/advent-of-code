from collections import Counter
from pathlib import Path
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
# file_path = BASE_DIR / '../../resources/input/2026/day03/input_story.txt'
file_path = BASE_DIR / '../../resources/input/2026/day03/input.txt'

def create_grid(lines: list):
    grid = []
    for line in lines:
        line = line.rstrip('\n')
        grid.append(list(line))
    return np.array(grid)

with open(file_path, 'r') as file:
    lines = file.readlines()

grid = create_grid(lines)
shape = grid.shape
width = shape[0]
height = shape[1]

# print(grid)
# print(f"{shape}: {width} x {height}")

number_of_squares = 0

for i in range(height):
    for j in range(i + 1, height):
        row1 = grid[i]
        row2 = grid[j]
        square_height = j - i;
        # print(f"row1:{row1}, row2:{row2}, square_height:{square_height}")
        
        for k in range(width):
            if (grid[i][k] != '#' or grid[j][k] != '#'):
                continue
            for l in range(k + 1, width):
                if (grid[i][l] != '#' or grid[j][l] != '#' or (l - k) != square_height):
                    continue
                # print(f"match! i:{i}, j:{j}, k:{k}, l:{l}")
                number_of_squares += 1

print(f"Part 1: {number_of_squares}")