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


def check_others(y: int, x: int, dy: int, dx: int) -> bool:
    for ddy, ddx in ((dx + dy, dx - dy), (dx, -dy)):
        new_y = y + ddy
        new_x = x + ddx
        if (
            new_x < 0
            or new_x >= len(grid[0])
            or new_y < 0
            or new_y >= len(grid)
            or not grid[new_y][new_x]
        ):
            return False
    return True


count = 0
for y, line in enumerate(grid):
    for x, pos in enumerate(line):
        if not grid[y][x]:
            continue
        for y2 in range(y, len(grid)):
            for x2 in range(x + 1, len(line)):
                if grid[y2][x2] and check_others(y, x, y2 - y, x2 - x):
                    count += 1

print(f"Part 2: {count}")
