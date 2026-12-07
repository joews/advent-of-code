test_input_str = "vbgyor"

SEQ = list("roygbvroygbv")
program = list(open("./input/input_2.txt").read())

cursor = 0
distance = 0

for step in program:
    next = SEQ.index(step, cursor + 1)
    distance += next - cursor
    cursor = SEQ.index(step)

print(distance)
