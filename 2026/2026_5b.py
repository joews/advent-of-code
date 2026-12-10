import re
from itertools import combinations_with_replacement

test_input_str = "[9] [*9] [/2] [1->9] [oct] [bksp]"
input_str = open("./input/input_2026_5.txt").read()


def parse(input_str):
    return [t[1:-1] for t in input_str.strip().split(" ")]


def get_val(tokens):
    return len(tokens) and int("".join(tokens)) or 0


def set_val(tokens, num):
    tokens.clear()
    tokens.extend(list(str(num)))
    return tokens


def step(tokens, label):

    if re.fullmatch("\\d+", label):
        tokens.append(label)
    elif "*" in label:
        if len(tokens):
            tokens = set_val(tokens, get_val(tokens) * int(label[1:]))
    elif "/" in label:
        if len(tokens):
            tokens = set_val(tokens, get_val(tokens) // int(label[1:]))
    elif "->" in label:
        l, r = label.split("->")
        if len(tokens):
            tokens = [t == l and r or t for t in tokens]
        else:
            # 0 ->
            tokens.append(r)
    elif label == "oct":
        o = oct(get_val(tokens))[2:]
        tokens = set_val(tokens, int(o))
    elif label == "bksp":
        if len(tokens):
            tokens.pop()

    return tokens


buttons = parse(input_str)
# buttons = parse(test_input_str)
result = set()


for b in buttons:
    stack = [([], b)]
    while len(stack):
        last_tokens, button = stack.pop()
        next_tokens = step(last_tokens.copy(), button)
        val = get_val(next_tokens)

        if val > 9999 or val in result:
            continue

        result.add(val)
        for next_button in buttons:
            stack.append((next_tokens, next_button))

print(sum(result))
