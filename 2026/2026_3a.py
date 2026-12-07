def parse(input_str):
    return [list(s) for s in input_str.strip().splitlines()]


test_input_str = """
#####
#####
#####
#####
#####
"""

grid = parse(open("./input/input_2026_3.txt").read())
# grid = parse(test_input_str)

W = len(grid[0])
H = len(grid)

result = 0

for y in range(H):
    for x in range(W):
        if grid[y][x] == "#":
            for d in range(1, H - y):
                if x + d >= W:
                    continue

                if (
                    grid[y + d][x] == "#"
                    and grid[y][x + d] == "#"
                    and grid[y + d][x + d] == "#"
                ):
                    result += 1

print(result)
