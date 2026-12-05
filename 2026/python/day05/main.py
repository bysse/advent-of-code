import sys

from std import *


def parse(input):
    buttons = []
    for btn in input.replace("[", "").replace("]", "").split(" "):
        if btn[0] == "*":
            buttons.append(("*", int(btn[1])))
        elif btn[0] == "/":
            buttons.append(("//", int(btn[1])))
        elif len(btn) == 1:
            buttons.append(("=", int(btn[0])))
        elif "->" in btn:
            buttons.append((">", (btn[0], btn[3])))
        else:
            buttons.append((btn, None))

    return buttons


def eval_button(screen, btn):
    if btn[0] == "=":
        return btn[1] if screen == 0 else screen*10 + btn[1]
    if btn[0] == "*":
        return screen * btn[1]
    if btn[0] == "//":
        return screen // btn[1]
    if btn[0] == ">":
        return int(str(screen).replace(btn[1][0], btn[1][1]))
    if btn[0] == "bksp":
        return screen // 10
    return int(f"{screen:o}")

def part1(input):
    buttons = parse(input)
    numbers = {0}
    for i in range(3):
        nn = set()
        for n in numbers:
            for btn in buttons:
                nn.add(eval_button(n, btn))
        numbers = nn
        numbers.remove(0)
    return sum(numbers)


def part2(input):
    buttons = parse(input)
    numbers = {0}
    for i in range(20):
        nn = set()
        for n in numbers:
            for btn in buttons:
                v = eval_button(n, btn)
                if v > 9999:
                    continue
                nn.add(v)

        if len(numbers) == len(nn):
            break
        numbers = nn
        numbers.remove(0)
    return sum(numbers)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
