import fileinput

grid: list[list[bool]] = []
for input_line in fileinput.input():
    grid.append([x == "#" for x in list(input_line.strip())])

count = 0
for y, line in enumerate(grid):
    for x, pos in enumerate(line):
        if not pos:
            continue
        for x2 in range(x + 1, len(line)):
            if (
                line[x2]
                and (y2 := y + x2 - x) < len(grid)
                and grid[y2][x]
                and grid[y2][x2]
            ):
                count += 1

print(f"Part 1: {count}")
