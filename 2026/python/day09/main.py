import sys

from std import *

PART = {
    '|': {(0, -1), (0, 1)},
    '-': {(-1, 0), (1, 0)},
    'F': {(1, 0), (0, 1)},
    '7': {(-1, 0), (0, 1)},
    'L': {(0, -1), (1, 0)},
    'J': {(0, -1), (-1, 0)},
}


def select_piece(ns):
    for piece, connections in PART.items():
        if connections == ns:
            return piece
    return '.'


def score(field):
    piece = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    w, h = len(field[0]), len(field)
    cost = 0
    for y in range(h):
        for x in range(w):
            cost += piece[field[y][x]] * (1 + x*1000 + y)

    return cost


def part1(input):
    field = [list(row) for row in input.splitlines()]
    w, h = len(field[0]), len(field)

    def get(x, y):
        if x < 0 or x >= w or y < 0 or y >= h:
            return '#'
        return field[y][x]

    def neighbors(x, y):
        on = set()
        fn = set()
        n0 = get(x - 1, y + 0)
        n1 = get(x + 1, y + 0)
        n2 = get(x + 0, y - 1)
        n3 = get(x + 0, y + 1)

        if n0 in ['.', 'F', 'L', '-']:
            on.add((-1, 0))
            if n0 != '.':
                fn.add((-1, 0))
        if n1 in ['.', 'J', '7', '-']:
            on.add((1, 0))
            if n1 != '.':
                fn.add((1, 0))
        if n2 in ['.', 'F', '7', '|']:
            on.add((0, -1))
            if n2 != '.':
                fn.add((0, -1))
        if n3 in ['.', 'L', 'J', '|']:
            on.add((0, 1))
            if n3 != '.':
                fn.add((0, 1))
        return on, fn

    for iter in range(1000000):
        placed = 0
        for y in range(h):
            for x in range(w):
                if get(x, y) != '.':
                    continue
                on, fn = neighbors(x, y)
                if len(fn) == 2:
                    field[y][x] = select_piece(fn)
                    placed += 1
                    continue

                if len(on) == 2:
                    field[y][x] = select_piece(on)
                    placed += 1
        print(placed)
        if placed == 0:
            print("DONE")
            break

    print("\n".join([str(x) for x in field]))
    # too low 7337745620
    return score(field)


def part2(input):
    return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
