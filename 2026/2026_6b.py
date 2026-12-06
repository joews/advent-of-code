from collections import defaultdict, Counter
from math import sqrt

test_input_str = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def parse(input_str):
    edges = defaultdict(list)
    lines = [s for s in input_str.strip().split("\n") if s]
    for line in lines:
        l, rs = line.split("-")
        for r in rs.split(","):
            edges[l].append(r)
            edges[r].append(l)

    return edges


input_str = open("./input/input_6.txt").read()
# input_str = test_input_str

graph = parse(input_str)
corners = [k for k, v in graph.items() if len(v) == 2]
edges = [k for k, v in graph.items() if len(v) == 3]
size = int(sqrt(len(graph)))

LIMIT = 10000
ANGLES = [(1, 0), (0, 1), (-1, 0), (0, -1)]

# Approach
# 1. Lay out the graph as a grid, using each combination of top-left corner and first neighbour
# 2. For each comnbination, translate to match the target node positions


# Run a single permutation, laying out the grid from one corner
# and starting with either the first or second connected node
def run_permutation(start_corner, start_dir):
    # print(f"run_permutation({start_corner}, {start_dir})")

    # Algorithm:
    # Start at the top-left, and spiral in one complete circuit at a time until we hit the centre.
    coords = {}
    outer = set()
    permutation_start = corners[start_corner]

    def is_corner(n):
        n_outer = len([a for a in graph[n] if a in outer])
        return len(graph[n]) - n_outer == 2

    def is_edge(n):
        n_outer = len([a for a in graph[n] if a in outer])
        return len(graph[n]) - n_outer == 3

    def circuit_neighbours(n):
        return [a for a in graph[n] if a not in outer and (is_corner(a) or is_edge(a))]

    def circuit(top_left, x, y, last_circuit):
        i = 0
        visited = []
        coords[top_left] = (x, y)

        adj = circuit_neighbours(top_left)

        if len(adj) == 0:
            # Base case: we have reached the single centre node
            return (None, None, None, None)

        if len(outer) == 0:
            # If this is the outer row, pick the permutation's start direction
            start_node = adj[start_dir]
        else:
            # Otherwise the direction is fixed by the outer row, and we need to
            # pick the neighbour the matches the row outside this one
            if adj[0] in graph[last_circuit[1]]:
                start_node = adj[0]
            else:
                start_node = adj[1]

        # A lot of duplication in selecting the first (here) and subsequent nodes (in loop)
        angle = 0
        dx, dy = ANGLES[angle]

        cx = x + dx
        cy = y + dy

        next = start_node

        while i < LIMIT:
            i += 1

            visited.append(next)
            coords[next] = (cx, cy)

            new_neighbours = [n for n in circuit_neighbours(next) if n not in visited]
            if len(new_neighbours) == 0:
                # We arrived back at the top-left, this circuit is finished
                break

            # super hacky: don't flip back to the top left corner when selecting the neighour for the first
            # iteration of each loop.
            # could probably factor this out by removing the next neighbour logic duplication
            if (len(new_neighbours)) > 1:
                next_neighbour = new_neighbours[0]
                if len(visited) < 2 and next_neighbour == top_left:
                    next_neighbour = new_neighbours[1]
            else:
                next_neighbour = new_neighbours[0]

            if is_corner(next):
                angle += 1
                dx = ANGLES[angle][0]
                dy = ANGLES[angle][1]

            cx += dx
            cy += dy
            next = next_neighbour

        outer.update(visited)

        next_circuit_top_left = [n for n in graph[visited[0]] if n not in outer][0]
        return (next_circuit_top_left, cx + 1, cy + 1, visited)

    # Run the permutation
    circuit_start = permutation_start
    x = 0
    y = 0
    depth = 0
    last_circuit = []

    while circuit_start:
        depth += 1
        circuit_start, x, y, last_circuit = circuit(circuit_start, x, y, last_circuit)

    return coords


def coords_to_grid(coords):
    grid = [[0] * size for _ in range(size)]

    for k, (x, y) in coords.items():
        grid[y][x] = k

    return grid


def debug(coords):
    grid = coords_to_grid(coords)

    for row in grid:
        print(" ".join([s.rjust(4) for s in row]))


def delta(a, b):
    ax, ay = a
    bx, by = b

    return ((ax - bx), (ay - by))


# The test/real node target positions
if size == 3:
    TARGET = "7"
    T_ONE = (11, 20)
    T_TWO = (10, 22)
    T_THREE = (12, 20)
else:
    TARGET = "2026"
    T_ONE = (47, 30)
    T_TWO = (29, 59)
    T_THREE = (56, 35)


# Debug tool: check that the grid is a valid layout of the graph
def verify(coords):
    print("Start verify")
    ok_count = 0
    err_count = 0

    for id, adj in graph.items():
        idx, idy = coords[id]

        for a in adj:
            ax, ay = coords[a]
            dx = abs(idx - ax)
            dy = abs(idy - ay)

            if dx > 1 or dy > 1:
                err_count += 1
                print(
                    f"verify ERROR: {id} and {a} should be adjacent but delta is ({dx, dy})"
                )
            else:
                ok_count += 1

    print(f"Verify complete: {ok_count} ok, {err_count} bad")


np = 1
for corner in [0, 1, 2, 3]:
    for dir in [0, 1]:
        coords = run_permutation(corner, dir)
        # print("Start permutation", np)
        np += 1

        # verify(coords)
        # debug(coords)

        one = coords["1"]
        two = coords["2"]
        three = coords["3"]

        # Check how far we would need to transpose for id 1 to match the target
        dx, dy = delta(T_ONE, one)

        # Then see if ids 2 and 3 both match with this delta
        if (dx, dy) == delta(T_TWO, two) == delta(T_THREE, three):
            # All three nodes match, valid solution
            res = coords[TARGET]
            print(f"{res[0] + dx},{res[1] + dy}")
            exit()
