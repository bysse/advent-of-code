import sys

from std import *

delta_to_mask = {(-1, 0): 1, (1, 0): 2, (0, -1): 4, (0, 1): 8}
mask_to_delta = {v: k for k,v in delta_to_mask.items()}
piece_to_mask = {'|': 12, '-': 3, 'F': 10, '7': 9, 'L': 6, 'J': 5, '.': 15, '#': 0}
mask_to_piece = {v: k for k, v in piece_to_mask.items() if k not in '.#'}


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
        for dp, mask in delta_to_mask.items():
            n = get(x + dp[0], y + dp[1])
            if n == '.':
                on |= mask
            elif n in piece_to_mask:
                fn |= swap(piece_to_mask[n]) & mask
        on |= fn
        return on, fn

    while True:
        placed = 0
        for y in range(h):
            for x in range(w):
                if get(x, y) != '.':
                    continue
                on, fn = neighbors(x, y)
                if fn in mask_to_piece:
                    field[y][x] = mask_to_piece[fn]
                    placed += 1
                    continue
                if on in mask_to_piece:
                    field[y][x] = mask_to_piece[on]
                    placed += 1
        if placed == 0:
            print("DONE")
            break

    return field

def valid_exits(piece_mask):
    exits = []
    for dp, mask in delta_to_mask.items():
        if mask & piece_mask != 0:
            exits.append(dp)
    return exits


def part1(input):
    field = solve(input)
    return score(field)


def valid_pieces(constraint):
    valid = []
    for mask, piece in mask_to_piece.items():
        if mask & constraint == 0:
            # does not fit the single constraint
            continue
        valid.append(piece)
    return valid


def part2(input):
    field = solve(input)
    w, h = len(field[0]), len(field)
    target = w * h

    def get(x, y):
        if x < 0 or x >= w or y < 0 or y >= h:
            return '#'
        return field[y][x]

    def neighbors(x, y):
        fn = 0
        for dp, mask in delta_to_mask.items():
            n = get(x + dp[0], y + dp[1])
            if n != '.' and n in piece_to_mask:
                fn |= swap(piece_to_mask[n]) & mask
        return fn

    def find_valid_pieces(entry_dir, pos, fm):
        valid = []
        for p in valid_pieces(entry_dir):
            exit_bit = piece_to_mask[p] & ~entry_dir
            if fm & ~exit_bit != 0:
                continue
            dp = mask_to_delta[exit_bit]
            np = (pos[0] + dp[0], pos[1] + dp[1])
            if piece_to_mask[get(*np)] & swap(exit_bit) == 0:
                continue
            valid.append(p)
        return valid

    def restore(item):
        field[item[0][1]][item[0][0]] = item[1]
        visited.remove(item[0])

    visited = set()
    stack = [
        # pos, original, entry, alternatives
        [(0,0), field[0][0], 15, []]
    ]

    for _ in range(4):
        item = stack[-1]
        pos, original, entry, alt = item

        if alt:
            # we have alternatives to try
            item[3] = alt[1:]
            piece = alt[0]

            # TODO: place and move
            pass

        if pos in visited:
            if len(stack) == target:
                break
            restore(item)
            continue

        n = get(*pos)
        visited.add(pos)

        if n != '.':
            # just follow the piece
            for dp in valid_exits(piece_to_mask[n]):
                np = (pos[0] + dp[0], pos[1] + dp[1])
                if np not in visited:
                    stack.append(
                        (np, n, delta_to_mask[dp], [])
                    )
                    break
        else:
            fm = neighbors(*pos) & ~entry
            valid = find_valid_pieces(entry, pos, fm)


            print(valid)


    return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
