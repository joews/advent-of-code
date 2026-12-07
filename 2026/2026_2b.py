from collections import Counter

SEQ = list("roygbvroygbv")
input_program = list(open("./input/input_2.txt").read())

# 1. Optimise
counts = Counter(input_program)
start = "r"
si = SEQ.index(start, 6)
order = SEQ[si : si - 6 : -1]

parts = [c * counts.get(c) for c in order if c in counts]
program = "".join(parts)

# 2. Count (part 1 solution)
cursor = 0
distance = 0

for step in program:
    next = SEQ.index(step, cursor + 1)
    distance += next - cursor
    cursor = SEQ.index(step)

print(distance)
