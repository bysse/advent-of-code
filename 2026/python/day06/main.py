import collections
import math
import sys

from std import *


def parse(input):
    net = collections.defaultdict(set)
    for line in input.split("\n"):
        a, cs = line.split("-")
        a = int(a)
        for b in [int(x) for x in cs.split(",")]:
            net[a].add(b)
            net[b].add(a)
    return net


def part1(input):
    net = parse(input)

    for i in range(1000):
        remove = []
        for n, ns in net.items():
            if len(ns) != 4:
                remove.append(n)

        for n in remove:
            for nn in net[n]:
                net[nn].remove(n)
            del net[n]

        if len(net) <= 1:
            break

    center, _ = list(net.items())[0]
    return center


def find_corner(net):
    for n in net:
        if len(net[n]) == 2:
            return n
    return None


def find_edge(net, node, visited):
    for n in net[node]:
        if n == node or n in visited:
            continue
        if len(net[n]) <= 3:
            return n
    return None


def position_layer(net, n0, pos):
    delta = (1, 0)
    nodes = {n0: pos}
    for i in range(10000):
        n1 = find_edge(net, n0, nodes)
        if not n1:
            break
        pos = (pos[0] + delta[0], pos[1] + delta[1])
        nodes[n1] = pos
        n0 = n1
        if len(net[n1]) == 2:
            delta = (-delta[1], delta[0])
    return nodes


def find_next_start(net, layer, pos):
    for n, p in layer.items():
        if p == pos:
            for nn in net[n]:
                if nn not in layer:
                    return nn
    return None


def normalize(p):
    l = math.sqrt(p[0] * p[0] + p[1] * p[1])
    return p[0] / l, p[1] / l


def part2(input):
    net = parse(input)

    fixed = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    target = 2026

    if len(net) < 10:
        fixed = {1: (11, 20), 2: (10, 22), 3:(12, 20)}
        target = 7

    field = {}
    start_pos = (0, 0)
    start_node = find_corner(net)

    for i in range(100):
        layer = position_layer(net, start_node, start_pos)
        if not layer:
            break

        # commit positions
        for n, p in layer.items():
            field[n] = p

        # find next start
        start_node = find_next_start(net, layer, (start_pos[0] + 1, start_pos[1]))
        start_pos = (start_pos[0] + 1, start_pos[1] + 1)

        # remove layer from net
        for n in layer:
            for nn in net[n]:
                if nn not in layer:
                    net[nn].remove(n)
            del net[n]
        if not net:
            break

    # calculate the transform
    a1, a2, a3 = field[1], field[2], field[3]
    b1, b2, b3 = fixed[1], fixed[2], fixed[3]

    # flip check
    cross_a = (a2[0] - a1[0]) * (a3[1] - a1[1]) - (a2[1] - a1[1]) * (a3[0] - a1[0])
    cross_b = (b2[0] - b1[0]) * (b3[1] - b1[1]) - (b2[1] - b1[1]) * (b3[0] - b1[0])
    m = -1 if cross_a * cross_b < 0 else 1

    # normalized bases, use normal as other base
    #  Mu = | ux -uv |
    #       | uy  ux |
    u = normalize((a2[0] - a1[0], a2[1] - a1[1]))

    #  Mu = | vx -vv*m |
    #       | vy  vx*m |
    v = normalize((b2[0] - b1[0], b2[1] - b1[1]))

    # R = Mu * Mv^(-1) -> Mu * My'
    r00 = round(v[0] * u[0] + m * v[1] * u[1])
    r01 = round(v[0] * u[1] - m * v[1] * u[0])
    r10 = round(v[1] * u[0] - m * v[0] * u[1])
    r11 = round(v[1] * u[1] + m * v[0] * u[0])

    # T = b1 + R*a1
    tx = b1[0] - (r00 * a1[0] + r01 * a1[1])
    ty = b1[1] - (r10 * a1[0] + r11 * a1[1])

    # pos = p * R + T
    p = field[target]
    x = r00 * p[0] + r01 * p[1] + tx
    y = r10 * p[0] + r11 * p[1] + ty

    return f"{x},{y}"


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    input = read(path)
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))
