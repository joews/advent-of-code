from collections import defaultdict, Counter

test_input_str = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

input_str = open("./input/input_6.txt").read()
# input_str = test_input_str


def parse(input_str):
    edges = defaultdict(list)
    lines = [s for s in input_str.strip().split("\n") if s]
    for line in lines:
        l, rs = line.split("-")
        for r in rs.split(","):
            edges[l].append(r)
            edges[r].append(l)

    return edges


edges = parse(input_str)
grid_corners = [k for k, v in edges.items() if len(v) == 2]

visited = set()
next = grid_corners[:]

# Algorithm
# 1. Start at the corners
# 2. Traverse neighbours
# 3. The centre is the node where we've already visited every neighbour
LIMIT = 10000
i = 0

while i < LIMIT:
    id = next.pop(0)
    if id in visited:
        continue

    new_adj = [a for a in edges[id] if a not in visited]
    if len(new_adj) == 0:
        print(id)
        break

    next.extend(new_adj)
    visited.add(id)
    i += 1
