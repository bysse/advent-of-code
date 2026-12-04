import sys

from std import *


def verify_op(code, op_size):
    op = list(code[0:op_size])
    i = op_size
    j = 0
    while i < len(code):
        if code[i] != op[j]:
            if op[j] == '?':
                op[j] = code[i]
            elif code[i] != '?':
                return None
        i += 1
        j += 1
        if j >= op_size:
            j = 0
    return ''.join(op)


def find_sub_code(code):
    for op_size in range(1, len(code)):
        if op := verify_op(code, op_size):
            return op
    return code


def part1(input):
    op_count = 0
    for code in input.split("\n"):
        op = find_sub_code(code)
        assert op
        op_count += len(op)

    return op_count


def part2(input):
    code = input.replace("\n", "")
    op = find_sub_code(code)
    if not op:
        raise "No code found for " + str(code)
    return len(op)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
