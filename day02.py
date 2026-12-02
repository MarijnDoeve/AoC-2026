import fileinput
from collections import defaultdict

rainbow = list("roygbv")

distance_map = {}

rainbow_length = len(rainbow)

for i, colour in enumerate(rainbow):
    colour_map = {}

    for dist, j in enumerate(range(i + 1, i + rainbow_length + 1)):
        colour_map[rainbow[j % rainbow_length]] = dist + 1

    distance_map[rainbow[i]] = colour_map

program = list(fileinput.input().readline().strip())

total = 0
current = "r"

for step in program:
    total += distance_map[current][step]
    current = step

print(f"Part 1: {total}")


counts: defaultdict[str, int] = defaultdict(int)

for thing in program:
    counts[thing] += 1

total = 0
current = "r"

for cursor in list("rvbgyo"):
    if counts[cursor] == 0:
        continue
    total += distance_map[current][cursor]
    total += (counts[cursor] - 1) * 6
    current = cursor

print(f"Part 2: {total}")
