package main

import (
	"aoc2026/std"
	"fmt"
	"math"
	"slices"
	"strings"
)

// Input is the parsed puzzle input, shared by both parts. Parts must not mutate it.
type Input = []Node

type FixedNode struct {
	id  int
	pos std.Point
}

func parse(input string) Input {
	lines := strings.Split(input, "\n")
	nodes := make([]Node, 2*len(lines))
	maxId := 0

	for _, line := range lines {
		part := strings.Split(line, "-")

		id := std.ParseInt(part[0])
		maxId = max(maxId, id)
		for ns := range strings.SplitSeq(part[1], ",") {
			n := std.ParseInt(ns)
			maxId = max(maxId, n)
			nodes[id].Add(n)

			nodes[n].Add(id)
		}
	}
	return nodes[:maxId+1]
}

// Parts may return int or string.
func part1(in Input) int {
	net := slices.Clone(in)
	remove := make([]int, 0, len(net))

	for range 1000 {
		remove = remove[:0]
		for id, node := range net {
			if node.ns > 1 && node.ns < 4 {
				remove = append(remove, id)
			}
		}

		for _, id := range remove {
			for nn := range net[id].Values() {
				net[nn].Remove(id)
			}
			net[id].Clear()
		}

		if UsedNodes(net) <= 1 {
			break
		}
	}

	return FirstUsed(net)
}

func part2(in Input) string {
	net := slices.Clone(in)

	field := make([]std.Point, len(net))
	layer := make([]FixedNode, len(net))
	startPos := std.Point{X: 0, Y: 0}
	startNode := findCorner(net)

	for range 1000 {
		clear(layer)
		fixLayer(net, layer[:], startPos, startNode)

		firstEdgePos := std.Point{X: startPos.X + 1, Y: startPos.Y}
		for _, fn := range layer {
			if fn.id == 0 {
				continue
			}
			field[fn.id] = fn.pos

			if fn.pos == firstEdgePos {
				for nn := range net[fn.id].Values() {
					if layer[nn].id == 0 { // not used
						startNode = nn
						startPos.Add(1, 1)
						break
					}
				}
			}
		}

		// clean up
		for _, fn := range layer {
			if fn.id == 0 {
				continue
			}

			for nn := range net[fn.id].Values() {
				if layer[nn].id == 0 {
					net[nn].Remove(fn.id)
				}
			}

			net[fn.id].Clear()
		}

		if UsedNodes(net) == 0 {
			break
		}
	}

	a1 := field[1]
	a2 := field[2]
	a3 := field[3]

	target := 2026
	b1 := std.Point{X: 47, Y: 30}
	b2 := std.Point{X: 29, Y: 59}
	b3 := std.Point{X: 56, Y: 35}

	if len(net) <= 10 {
		target = 7
		b1 = std.Point{X: 11, Y: 20}
		b2 = std.Point{X: 10, Y: 22}
		b3 = std.Point{X: 12, Y: 20}
	}

	// flip check
	crossA := (a2.X-a1.X)*(a3.Y-a1.Y) - (a2.Y-a1.Y)*(a3.X-a1.X)
	crossB := (b2.X-b1.X)*(b3.Y-b1.Y) - (b2.Y-b1.Y)*(b3.X-b1.X)
	m := 1.0
	if crossA*crossB < 0 {
		m = -1.0
	}

	// normalized bases, use normal as other base
	//  Mu = | ux -uv |
	//       | uy  ux |
	ui := std.Point{X: a2.X - a1.X, Y: a2.Y - a1.Y}
	u := ui.Normalize()

	//  Mu = | vx -vv*m |
	//       | vy  vx*m |
	vi := std.Point{X: b2.X - b1.X, Y: b2.Y - b1.Y}
	v := vi.Normalize()

	// R = Mu * Mv^(-1) -> Mu * My'
	r00 := v.X*u.X + m*v.Y*u.Y
	r01 := v.X*u.Y - m*v.Y*u.X
	r10 := v.Y*u.X - m*v.X*u.Y
	r11 := v.Y*u.Y + m*v.X*u.X

	// T = b1 + R*a1
	tx := float64(b1.X) - (r00*float64(a1.X) + r01*float64(a1.Y))
	ty := float64(b1.Y) - (r10*float64(a1.X) + r11*float64(a1.Y))

	// pos = p * R + T
	p := field[target]
	x := int(math.Round(r00*float64(p.X) + r01*float64(p.Y) + tx))
	y := int(math.Round(r10*float64(p.X) + r11*float64(p.Y) + ty))

	return fmt.Sprintf("%d,%d", x, y)
}

func fixLayer(net Input, nodes []FixedNode, pos std.Point, n0 int) {
	nodes[n0] = FixedNode{id: n0, pos: pos}
	delta := [2]int{1, 0}

	for range 10000 {
		n1 := findEdge(net, n0, nodes)
		if n1 < 0 {
			break
		}
		pos.Add(delta[0], delta[1])
		nodes[n1] = FixedNode{id: n1, pos: pos}

		if net[n1].ns == 2 {
			delta[0], delta[1] = -delta[1], delta[0]
		}
		n0 = n1
	}
}

func findEdge(net Input, n0 int, nodes []FixedNode) int {
	for nn := range net[n0].Values() {
		if nn == n0 || nodes[nn].id > 0 {
			continue
		}
		if net[nn].used && net[nn].ns >= 1 && net[nn].ns < 4 {
			return nn
		}
	}
	return -1
}

func findCorner(net []Node) int {
	for id, n := range net {
		if n.ns == 2 {
			return id
		}
	}
	panic("no corner found")
}

func main() {
	std.Run(parse, part1, part2)
}
