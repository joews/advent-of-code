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


input = parse(open("./input/input_1.txt").read())
c = Counter(input)

top_values = [k for k, _ in c.most_common(3)]
print(prod(top_values))
