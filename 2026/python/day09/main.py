import sys

from std import *

positions = {(-1, 0): 1, (1, 0): 2, (0, -1): 4, (0, 1): 8}
piece_position = {'|': 12, '-': 3, 'F': 10, '7': 9, 'L': 6, 'J': 5, '.': 15, '#': 0}
code_piece = {v: k for k, v in piece_position.items() if k not in '.#'}


def swap(x):
    return ((x & 0b0101) << 1) | ((x & 0b1010) >> 1)


def score(field):
    piece_cost = {'.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    w, h = len(field[0]), len(field)
    cost = 0
    for y in range(h):
        for x in range(w):
            cost += piece_cost[field[y][x]] * (1 + x * 1000 + y)

    return cost


def solve(input):
    field = [list(row) for row in input.splitlines()]
    w, h = len(field[0]), len(field)

    def get(x, y):
        if x < 0 or x >= w or y < 0 or y >= h:
            return '#'
        return field[y][x]

    def neighbors(x, y):
        on, fn = 0, 0
        for dp, mask in positions.items():
            n = get(x + dp[0], y + dp[1])
            if n == '.':
                on |= mask
            elif n in piece_position:
                fn |= swap(piece_position[n]) & mask
        on |= fn
        return on, fn

    while True:
        placed = 0
        for y in range(h):
            for x in range(w):
                if get(x, y) != '.':
                    continue
                on, fn = neighbors(x, y)
                if fn in code_piece:
                    field[y][x] = code_piece[fn]
                    placed += 1
                    continue
                if on in code_piece:
                    field[y][x] = code_piece[on]
                    placed += 1
        if placed == 0:
            print("DONE")
            break

    return field

def valid_exits(piece_mask):
    exits = []
    for dp, mask in positions.items():
        if mask & piece_mask != 0:
            exits.append(dp)
    return exits


def part1(input):
    field = solve(input)
    return score(field)


def part2(input):
    field = solve(input)
    w, h = len(field[0]), len(field)
    target = w * h

    def get(x, y):
        if x < 0 or x >= w or y < 0 or y >= h:
            return '#'
        return field[y][x]

    def valid_pieces(constraint):
        valid = []
        for mask, piece in code_piece.items():
            if mask & constraint == 0:
                # does not fit the single constraint
                continue
            valid.append(piece)
        return valid

    visited = set()
    explore = (0,0)
    direction = 15

    for _ in range(4):
        print(explore)
        if explore in visited:
            break

        n = get(explore[0], explore[1])
        visited.add(explore)

        if n != '.':
            # just follow the piece
            for dp in valid_exits(piece_position[n]):
                np = (explore[0] + dp[0], explore[1] + dp[1])
                if np not in visited:
                    explore = np
                    direction = positions[dp]
                    break
        else:
            pieces = valid_pieces(swap(direction))
            # TODO: validate the pieces
            print(mask)



    return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
