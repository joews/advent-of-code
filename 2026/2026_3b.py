def parse(input_str):
    return [list(s) for s in input_str.strip().splitlines()]


test_input_str = """
#.###
.##.#
##.##
.#.#.
.##.#
"""

grid = parse(open("./input/input_2026_3.txt").read())
# grid = parse(test_input_str)

W = len(grid[0])
H = len(grid)

found = set()


def valid(y, x):
    return grid[y][x] == "#" and 0 <= y < H and 0 <= x < W


for y in range(H):
    for x in range(W):
        if grid[y][x] == "#":
            for dy in range(H):
                for dx in range(W):
                    if dx == dy == 0:
                        continue

                    # Start at top and work clockwise
                    vertices = [
                        (y, x),
                        (y + dy, x + dx),
                        (y + dy + dx, x + dx - dy),
                        (y + dx, x - dy),
                    ]

                    try:
                        if all([valid(v[0], v[1]) for v in vertices]):
                            key = str(sorted(vertices))
                            if not key in found:
                                found.add(key)

                    except IndexError:
                        pass

print(len(found))
