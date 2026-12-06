from collections import Counter
from math import prod

test_input_str = """
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


def parse(input_str):
    return [int(s.strip()) for s in input_str.split("\n") if s]


# input = parse(test_input_str)
input = parse(open("./input/input_1.txt").read())
c = Counter(input)

sorted = c.most_common()
least_common = [k for k, _ in sorted[-3:]]
