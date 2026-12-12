import sys

from std import *


def part1(input):
    acc = 2026
    for line in input.splitlines():
        inst = line.split(" ")
        if len(inst) > 5:
            c = int(inst[8])
            if inst[7] == "<" and acc >= c:
                continue
            elif inst[7] == ">" and acc <= c:
                continue

        a = acc if inst[2] == "acc" else int(inst[2])
        b = acc if inst[4] == "acc" else int(inst[4])
        if inst[3] == "+":
            acc = a + b
        elif inst[3] == "-":
            acc = a - b
    return acc


def parse(line):
    line = line.split(" ")
    op = []
    if line[2] == "acc":
        # acc = acc_old (+-) x
        x = int(line[4])
        if line[3] == "+":
            op.append(lambda acc: acc - x)
        else:
            op.append(lambda acc: acc + x)
    else:
        # acc = x (+-) acc_old
        x = int(line[2])
        if line[3] == "+":
            # acc = x + acc_old
            # acc_old = acc - x
            op.append(lambda acc: acc - x)
        else:
            # acc = x - acc_old
            # acc_old + acc = x
            # acc_old = x - acc
            op.append(lambda acc: x - acc)

    if len(line) <= 5:
        op.append(None)
        op.append(None)
    else:
        op.append(">" if line[7] == ">" else "<")
        op.append(int(line[8]))

    return tuple(op)


def part2(input):
    instructions = [parse(x) for x in input.splitlines()[::-1]]

    results = [(2026, 2026)]
    for transform, op, limit in instructions:
        results2 = []
        for a, b in results:
            ai, bi = transform(a), transform(b)
            ai, bi = min(ai, bi), max(ai, bi)

            if not op:
                results2.append((ai, bi))
                continue

            # keep the part that executes the instruction in ai-bi
            # keep the part that passes through in a-b

            if op == "<":
                bi = min(bi, limit-1)
                a = max(a, limit)
            else:
                ai = max(ai, limit+1)
                b = min(b, limit)

            if ai <= bi:
                results2.append((ai, bi))
            if a <= b:
                results2.append((a, b))


        # merge all ranges that can be merged to reduce the state
        results = sorted(results2)
        i = 0
        while i <len(results)-1:
            a, b = results[i]
            c, d = results[i+1]
            if b + 1 == c:
                results[i+1] = (a, d)
                results.pop(i)
            else:
                i += 1

    sum = 0
    for a, b in results:
        sum += b - a + 1

    return sum


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
