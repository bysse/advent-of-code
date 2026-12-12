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
    return solve_field( [list(row) for row in input.splitlines()])

def solve_field(field):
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
            # does not fit the single constraint
            continue
        valid.append(piece)
    return valid


def get_exit(pos, original, entry):
    exit_direction = piece_to_mask[original] & ~entry
    delta = mask_to_delta[exit_direction]
    return (pos[0] + delta[0], pos[1] + delta[1]), swap(exit_direction)


def find_loops(field):
    loops = []
    visited = set()

    def follow_loop(x, y):
        start = (x, y)
        mask = piece_to_mask[field[y][x]]
        entry = mask & -mask
        loop = []
        pos = start
        while True:
            loop.append(pos)
            visited.add(pos)
            pos, entry = get_exit(pos, field[pos[1]][pos[0]], entry)
            if pos == start:
                return loop

    for y, row in enumerate(field):
        for x, ch in enumerate(row):
            if ch == '#':
                continue
            if (x, y) in visited:
                continue
            loops.append(follow_loop(x, y))

    loop_of = {pos: i for i, loop in enumerate(loops) for pos in loop}
    return loops, loop_of


def is_link(field, a, b, mask):
    return piece_to_mask[field[a[1]][a[0]]] & mask and piece_to_mask[field[b[1]][b[0]]] & swap(mask)


def solve_vertical(x, y, field):
    b00, b10 = piece_to_mask[field[y][x]], piece_to_mask[field[y][x + 1]]
    field[y][x] = mask_to_piece[(b00 & ~2) | 8]  # remove right add down
    field[y][x + 1] = mask_to_piece[(b10 & ~1) | 8]  # remove left add down

    b01, b11 = piece_to_mask[field[y + 1][x]], piece_to_mask[field[y + 1][x + 1]]
    field[y + 1][x] = mask_to_piece[(b01 & ~2) | 4]  # remove right add up
    field[y + 1][x + 1] = mask_to_piece[(b11 & ~1) | 4]  # remove left add up


def solve_horizontal(x, y, field):
    b00, b10 = piece_to_mask[field[y][x]], piece_to_mask[field[y][x + 1]]
    field[y][x] = mask_to_piece[(b00 & ~8) | 2]  # remove down add right
    field[y][x + 1] = mask_to_piece[(b10 & ~8) | 1]  # remove down add left

    b01, b11 = piece_to_mask[field[y + 1][x]], piece_to_mask[field[y + 1][x + 1]]
    field[y + 1][x] = mask_to_piece[(b01 & ~4) | 2]  # remove up add right
    field[y + 1][x + 1] = mask_to_piece[(b11 & ~4) | 1]  # remove up add left


def part2(input):
    field = solve(input)
    w, h = len(field[0]), len(field)

    open_blocks = set()
    for y, row in enumerate(field):
        for x, ch in enumerate(row):
            if ch == '.':
                open_blocks.add((x, y))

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

        # no fixed entry from the neighbors
        alts = []
        for nm, nch in mask_to_piece.items():
            if nm & open_exits == nm and nm & forced_exist == forced_exist:
                alts.append(nch)
        return alts

    def rollback():
        while path:
            px, py, others = path.pop()
            field[py][px] = '.'
            if others:
                field[py][px] = others[0]
                path.append((px, py, others[1:]))
                return py * w + px + 1
        return -1

    path = []
    index = 0
    while index < w * h:
        x, y = index % w, index // w
        if field[y][x] != '.':
            index += 1
            continue

        alts = fix_cell(x, y)
        if alts:
            field[y][x] = alts[0]
            path.append((x, y, alts[1:]))
            index += 1
            continue

        index = rollback()
        if index < 0:
            return 0

    loop_list, loop_map = find_loops(field)

    loops = len(loop_list)
    while True:
        for y in range(h - 1):
            for x in range(w - 1):
                if (x, y) not in open_blocks or (x + 1, y) not in open_blocks:
                    continue
                if (x, y + 1) not in open_blocks or (x + 1, y + 1) not in open_blocks:
                    continue

                l00, l10 = loop_map[(x, y)], loop_map[(x + 1, y)],
                l01, l11 = loop_map[(x, y + 1)], loop_map[(x + 1, y + 1)],
                if l00 != l01 and is_link(field, (x, y), (x + 1, y), 2) and is_link(field, (x, y + 1), (x + 1, y + 1), 2):
                    solve_vertical(x, y, field)
                    for p in loop_list[l01]:
                        loop_map[p] = l00
                    loop_list[l00] += loop_list[l01]
                    loop_list[l01] = []

                elif l00 != l10 and is_link(field, (x, y), (x, y + 1), 8) and is_link(field, (x + 1, y), (x + 1, y + 1), 8):
                    solve_horizontal(x, y, field)
                    for p in loop_list[l10]:
                      loop_map[p] = l00
                    loop_list[l00] += loop_list[l10]
                    loop_list[l10] = []

        nl = sum(bool(x) for x in loop_list)
        if loops == nl:
            break
        loops = nl

    return score(field)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
