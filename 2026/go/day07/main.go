package main

import (
	"aoc2026/std"
	"fmt"
	"maps"
	"strings"
)

type Operation int

const (
	OpSet = iota
	OpRel
	OpMid
)

type Rule struct {
	Ids []string
	Op  Operation
	Pos std.Point
}

// Input is the parsed puzzle input, shared by both parts. Parts must not mutate it.
type Input = map[string]Rule

func parseCoord(s string) std.Point {
	p := strings.Split(s, ",")
	x := std.ParseInt(p[0])
	y := std.ParseInt(p[1])
	return std.Point{X: x, Y: y}
}

func parse(input string) Input {
	lines := strings.Split(input, "\n")
	rules := make(map[string]Rule, len(lines)+1)

	for _, line := range lines {
		part := strings.Split(line, " ")
		node := part[0]
		if part[3] == "from" {
			pos := parseCoord(part[2])
			a := part[4]
			rules[node] = Rule{[]string{node, a}, OpRel, pos}
		} else if part[2] == "between" {
			rules[node] = Rule{[]string{node, part[3], part[5]}, OpMid, std.Point{}}
		} else if part[2] == "at" {
			pos := parseCoord(part[3])
			rules[node] = Rule{[]string{node}, OpSet, pos}
		} else {
			panic("unhandled operation")
		}
	}

	return rules
}

// Parts may return int or string.
func part1(rulesIn Input) string {
	rules := maps.Clone(rulesIn)
	known := make(map[string]std.Point, len(rules))

	for node := range maps.Keys(rules) {
		rule := rules[node]
		if rule.Op == OpSet {
			known[node] = rule.Pos
			delete(rules, node)
		}
	}

	pos := search("SHOVEL", rules, known)
	return fmt.Sprintf("%d,%d", pos.X, pos.Y)
}

func search(node string, rules map[string]Rule, known map[string]std.Point) std.Point {
	pos, ok := known[node]
	if ok {
		return pos
	}

	rule := rules[node]
	deps := make([]std.Point, 2)

	for i, dep := range rule.Ids[1:] {
		deps[i] = search(dep, rules, known)
	}

	switch rule.Op {
	case OpRel:
		np := std.Point{X: rule.Pos.X + deps[0].X, Y: rule.Pos.Y + deps[0].Y}
		known[node] = np
		return np
	case OpMid:
		p0 := deps[0]
		p1 := deps[1]
		np := std.Point{X: (p0.X + p1.X) >> 1, Y: (p0.Y + p1.Y) >> 1}
		known[node] = np
		return np
	}

	panic("unhandled operation")
}

func part2(in Input) int {
	return 0
}

func main() {
	std.Run(parse, part1, part2)
}
