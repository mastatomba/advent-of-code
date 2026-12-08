from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
# file_path = BASE_DIR / '../../resources/input/2026/day06/input_story.txt'
file_path = BASE_DIR / '../../resources/input/2026/day06/input.txt'

class LightConnection:
    def __init__(self, from_light: int, to_lights: list):
        self.from_light = from_light
        self.to_lights = to_lights

    def __str__(self):
        return f"LightConnection(from_light={self.from_light}, to_lights={self.to_lights})"

    def get_key(self):
        return f"{self.from_light}"

def create_light_connections(lines: list):
    connections = []
    for line in lines:
        line = line.rstrip('\n')
        # print(f"line: {line}")

        # Parse the line and create a LightConnection object
        parts = line.split('-')
        if len(parts) == 2:
            from_light = int(parts[0])
            to_lights = [int(x) for x in parts[1].split(',')]
            connections.append(LightConnection(from_light, to_lights))
    return connections

with open(file_path, 'r') as file:
    lines = file.readlines()

connections = create_light_connections(lines)
counts = {}

for connection in connections:
    # print(connection)
    if (connection.from_light not in counts):
        counts[connection.from_light] = 0
    counts[connection.from_light] += len(connection.to_lights)

    for to_light in connection.to_lights:
        if (to_light not in counts):
            counts[to_light] = 0
        counts[to_light] += 1

number, count = max(counts.items(), key=lambda item: item[1])

print(f"Part 1: {number}")
# 790 is too high