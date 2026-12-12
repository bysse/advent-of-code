import sys

from std import *

delta_to_mask = {(-1, 0): 1, (1, 0): 2, (0, -1): 4, (0, 1): 8}
mask_to_delta = {v: k for k, v in delta_to_mask.items()}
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
            continue
        valid.append(piece)
    return valid


def get_exit(pos, original, entry):
    exit_direction = piece_to_mask[original] & ~entry
    delta = mask_to_delta[exit_direction]
    return (pos[0] + delta[0], pos[1] + delta[1]), swap(exit_direction)


def part2(input):
    field = solve(input)
    w, h = len(field[0]), len(field)
    cells = w * h - sum(row.count('#') for row in field)

    def get(x, y):
        if x < 0 or x >= w or y < 0 or y >= h:
            return '#'
        return field[y][x]

    def neighbors(x, y):
        on, fn = 0, 0
        for dp, mask in delta_to_mask.items():
            n = get(x + dp[0], y + dp[1])
            pm = piece_to_mask[n]
            if pm & swap(mask) != 0:
                on |= swap(pm) & mask
                if n != '.':
                    fn |= swap(pm) & mask
        return on, fn

    def fix_cell(x, y):
        open_exits, forced_exist = neighbors(x, y)
        if forced_exist in mask_to_piece:
            return [mask_to_piece[forced_exist]]

        alts = []
        for nm, nch in mask_to_piece.items():
            if nm & open_exits == nm and nm & forced_exist == forced_exist:
                alts.append(nch)
        return alts

    def single_loop():
        start = next((x, y) for y in range(h) for x in range(w) if field[y][x] != '#')
        mask = piece_to_mask[field[start[1]][start[0]]]
        entry = mask & -mask
        pos, steps = start, 0
        while True:
            pos, entry = get_exit(pos, field[pos[1]][pos[0]], entry)
            steps += 1
            if pos == start:
                return steps == cells

    def closes_early(x, y, piece):
        field[y][x] = piece
        try:
            mask = piece_to_mask[piece]
            pos, entry = (x, y), mask & -mask
            steps = 0
            while True:
                pos, entry = get_exit(pos, field[pos[1]][pos[0]], entry)
                steps += 1
                if pos == (x, y):
                    return steps != cells
                ch = get(*pos)
                if ch == '.' or ch == '#' or piece_to_mask[ch] & entry != entry:
                    return False
        finally:
            field[y][x] = '.'

    def backtrack():
        while path:
            px, py, others = path.pop()
            field[py][px] = '.'
            if others:
                field[py][px] = others[0]
                path.append((px, py, others[1:]))
                return py * w + px + 1
        return None

    path = []
    index = 0
    while True:
        if index == w * h:
            if single_loop():
                return score(field)
            index = backtrack()
            if index is None:
                return 0
            continue

        x, y = index % w, index // w
        if field[y][x] != '.':
            index += 1
            continue

        alts = [a for a in fix_cell(x, y) if not closes_early(x, y, a)]
        if alts:
            field[y][x] = alts[0]
            path.append((x, y, alts[1:]))
            index += 1
            continue

        index = backtrack()
        if index is None:
            return 0


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
