from math import ceil
from textwrap import wrap

test_input_str = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

input_str = open("./input/input_2026_4.txt").read()
# input_str = test_input_str


def parse(input_str):
    lines = [l.strip() for l in input_str.split()]
    return "".join(lines)


def check(target, n):
    constraints = list(target[:n])

    for i in range(len(target)):
        c = constraints[i % len(constraints)]
        t = target[i]

        if c == "?" and t != "?":
            # bind the wildcard to a placeholder
            constraints[i % len(constraints)] = t
        elif c != t and t != "?":
            return False

    return True


def solve(target):
    result = 0

    for n in range(1, len(target) + 1):
        if check(target, n):
            result += n
            break

    return result


sum = solve(parse(input_str))
print(sum)
