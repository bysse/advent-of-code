import collections
import sys

import numpy as np

from std import *

OP_SET = "set"
OP_REL = "rel"
OP_MID = "mid"


def coord(s):
    p = s.split(",")
    return int(p[0]), int(p[1])


def parse(input):
    ops = {}
    for line in input.splitlines():
        part = line.split(" ")
        node = part[0]
        if part[3] == "from":
            dx, dy = coord(part[2])
            other = part[4]
            ops[node] = (OP_REL, [other], dx, dy)
        elif part[2] == "between":
            ops[node] = (OP_MID, [part[3], part[5]])
        elif part[2] == "at":
            dx, dy = coord(part[3])
            ops[node] = (OP_SET, [], dx, dy)
        else:
            raise Exception("unknown op", part)
    return ops


def parse2(input):
    ops = []
    for line in input.splitlines():
        part = line.split(" ")
        node = part[0]
        if part[3] == "from":
            dx, dy = coord(part[2])
            other = part[4]
            ops.append((node, OP_REL, [other], dx, dy))
        elif part[2] == "between":
            ops.append((node, OP_MID, [part[3], part[5]]))
        elif part[2] == "at":
            dx, dy = coord(part[3])
            ops.append((node, OP_SET, [], dx, dy))
        else:
            raise Exception("unknown op", part)
    return ops

def search(node, nodes, known):
    if node in known:
        return known[node]

    op = nodes[node]
    deps = [search(d, nodes, known) for d in op[1]]

    if op[0] == OP_REL:
        p = deps[0]
        np = p[0] + op[2], p[1] + op[3]
        known[node] = np
        return np
    elif op[0] == OP_MID:
        p0 = deps[0]
        p1 = deps[1]
        np = (p0[0] + p1[0]) // 2, (p0[1] + p1[1]) // 2
        known[node] = np
        return np

    raise Exception("unknown op", op)


def part1(input):
    known = {}
    nodes = parse(input)

    for node in list(nodes.keys()):
        op = nodes[node]
        if op[0] == OP_SET:
            known[node] = (op[2], op[3])
            del nodes[node]

    p = search('SHOVEL', nodes, known)
    return f"{p[0]},{p[1]}"


def build_graph(rules):
    dependencies = collections.defaultdict(set)
    for rule in rules:
        level = set()
        level.add(rule[0])
        for d in rule[2]:
            level.add(d)
        for n in level:
            for m in level:
                dependencies[n].add(m)

    all = set()
    explore = {'X'}
    while len(explore) > 0:
        node = explore.pop()
        all.add(node)
        deps = dependencies[node]
        for d in deps:
            if d not in all:
                explore.add(d)

    return all

def part2(input):
    rules = parse2(input)
    used_nodes = build_graph(rules)

    used_rules = []
    for rule in rules:
        if rule[0] in used_nodes:
            used_rules.append(rule)
            continue
        for dep in rule[2]:
            if dep in used_nodes:
                used_rules.append(rule)
                break

    used_rules = rules

    id_map = {}
    for rule in used_rules:
        node = rule[0]
        if node not in id_map:
            id_map[node] = len(id_map)
        for dep in rule[2]:
            if dep not in id_map:
                id_map[dep] = len(id_map)


    # Mx = bx
    # My = by

    cols = len(id_map)
    rows = len(used_rules)

    M = np.zeros((rows, cols), dtype=float)
    bx = np.zeros(rows, dtype=float)
    by = np.zeros(rows, dtype=float)

    for row, rule in enumerate(used_rules):
        col = id_map[rule[0]]
        dep = rule[2]
        if rule[1] == OP_SET:
            M[row, col] = 1
            bx[row] = rule[3]
            by[row] = rule[4]
        elif rule[1] == OP_REL:
            # A - B = delta
            M[row, col] = 1
            M[row, id_map[dep[0]]] = -1
            bx[row] = rule[3]
            by[row] = rule[4]
        elif rule[1] == OP_MID:
            # A - (0.5*B + 0.5*C) = 0
            # 2*A - B - C = 0
            M[row, col] = 2
            M[row, id_map[dep[0]]] = -1
            M[row, id_map[dep[1]]] = -1
        else:
            raise Exception("unknown op", rule)

    x, residuals_x, rank, s = np.linalg.lstsq(M, bx, rcond=None)
    y, residuals_y, rank, s = np.linalg.lstsq(M, by, rcond=None)

    col = id_map['X']
    xp = round(x[col])
    yp = round(y[col])

    return f"{xp},{yp}"

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
