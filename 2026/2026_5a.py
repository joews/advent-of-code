import re
from itertools import combinations_with_replacement

test_input_str = "[9] [*9] [/2] [1->9] [oct] [bksp]"
input_str = open("./input/input_2026_5.txt").read()


def parse(input_str):
    return [t[1:-1] for t in input_str.strip().split(" ")]


def get_val():
    return len(tokens) and int("".join(tokens)) or 0


def set_val(num):
    tokens.clear()
    tokens.extend(list(str(num)))


def step(label):
    global tokens

    if re.fullmatch("\\d+", label):
        tokens.append(label)
    elif "*" in label:
        if len(tokens):
            set_val(get_val() * int(label[1:]))
    elif "/" in label:
        if len(tokens):
            set_val(get_val() // int(label[1:]))
    elif "->" in label:
        l, r = label.split("->")
        if len(tokens):
            tokens = [t == l and r or t for t in tokens]
        else:
            tokens.append(r)
    elif label == "oct":
        o = oct(get_val())[2:]
        set_val(int(o))
    elif label == "bksp":
        if len(tokens):
            tokens.pop()

    return tokens


def execute(program):
    global tokens
    tokens = []
    for p in program:
        step(p)

    return get_val()


def permute(buttons):
    out = []

    for n in buttons:
        # length 1
        out.append([n])

        # length 2
        for b2 in buttons:
            out.append([n, b2])

            # length 3
            for b3 in buttons:
                out.append([n, b2, b3])

    return out


buttons = parse(input_str)
# buttons = parse(test_input_str)

result = set()
programs = permute(buttons)

for p in sorted(programs):
    res = execute(p)
    result.add(res)

print(sum(result))
