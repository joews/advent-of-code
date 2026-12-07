from math import ceil
from textwrap import wrap

test_input_str = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

input_str = open("./input/input_2026_4.txt").read()


def parse(input_str):
    return [list(line) for line in input_str.strip().split()]


def verify(substr, target):
    for i in range(len(target)):
        c = substr[i % len(substr)]
        if c != target[i] and target[i] != "?":
            print(c)
            return False
    return True


def debug(constraint, target):
    n = len(constraint)
    ts = "".join(target)
    cs = ("".join(constraint) * ceil(len(target) / n))[: len(target)]

    print(f"{"".join(constraint)} ({n})")
    print("|".join(wrap(cs, width=n)))
    print("|".join(wrap(ts, width=n)))
    print("----------\n")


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

    # if not

    # debug(constraints, target)
    return True


def solve(target):
    result = 0

    for n in range(1, len(target) + 1):
        if check(target, n):
            result += n
            break

    return result


sum = 0
lines = 0
for line in parse(input_str):
    lines += 1
    sum += solve(line)

print(sum)
