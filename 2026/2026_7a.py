test_input_str = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

input_str = open("./input/input_2026_7.txt").read()


def parse_coords(str):
    return [int(s) for s in str.split(",")]


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def midpoint(a, b):
    xs = sorted([a[0], b[0]])
    ys = sorted([a[1], b[1]])

    dx = (xs[1] - xs[0]) / 2
    dy = (ys[1] - ys[0]) / 2

    return (int(xs[0] + dx), int(ys[0] + dy))


def parse(input_str):
    lines = input_str.strip().splitlines()
    out = {}

    for line in lines:
        tokens = line.split(" ")
        if "is at" in line:
            out[tokens[0]] = ("at", parse_coords(tokens[3]))
        elif "from" in line:
            out[tokens[0]] = ("from", tokens[4], parse_coords(tokens[2]))
        elif "between" in line:
            out[tokens[0]] = ("between", tokens[3], tokens[5])
        else:
            raise Exception("Bad Line: " + line)

    return out


# input = parse(test_input_str)
input = parse(input_str)


def visit(node):
    match node[0]:
        case "at":
            return node[1]
        case "from":
            child = visit(input[node[1]])
            return add(node[2], child)
        case "between":
            l = visit(input[node[1]])
            r = visit(input[node[2]])
            return midpoint(l, r)


res = visit(input["SHOVEL"])
print(f"{res[0]},{res[1]}")
