package main

import (
	"aoc2026/std"
	"fmt"
	"log"
	"math"
	"strings"

	"gonum.org/v1/gonum/mat"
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
type Input = []Rule

func parseCoord(s string) std.Point {
	p := strings.Split(s, ",")
	x := std.ParseInt(p[0])
	y := std.ParseInt(p[1])
	return std.Point{X: x, Y: y}
}

func parse(input string) Input {
	lines := strings.Split(input, "\n")
	rules := make([]Rule, 0, len(lines))

	for _, line := range lines {
		part := strings.Split(line, " ")
		node := part[0]
		if part[3] == "from" {
			pos := parseCoord(part[2])
			a := part[4]
			rules = append(rules, Rule{[]string{node, a}, OpRel, pos})
		} else if part[2] == "between" {
			rules = append(rules, Rule{[]string{node, part[3], part[5]}, OpMid, std.Point{}})
		} else if part[2] == "at" {
			pos := parseCoord(part[3])
			rules = append(rules, Rule{[]string{node}, OpSet, pos})
		} else {
			panic("unhandled operation")
		}
	}

	return rules
}

// Parts may return int or string.
func part1(rulesIn Input) string {
	rules := make(map[string]Rule, len(rulesIn))
	known := make(map[string]std.Point, len(rules))

	for _, rule := range rulesIn {
		if rule.Op == OpSet {
			known[rule.Ids[0]] = rule.Pos
		} else {
			rules[rule.Ids[0]] = rule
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
	default:
		panic("unhandled operation")
	}
}

func part2(rules Input) string {
	// solve as much simple equations as we can before
	known := make(map[string]std.Point, len(rules))
	for {
		fixed := 0
		for _, rule := range rules {
			switch rule.Op {
			case OpSet:
				if _, ok := known[rule.Ids[0]]; !ok {
					fixed++
					known[rule.Ids[0]] = rule.Pos
				}
				break
			case OpRel:
				p0, ok0 := known[rule.Ids[0]]
				p1, ok1 := known[rule.Ids[1]]

				if !ok0 && ok1 {
					known[rule.Ids[0]] = std.Point{X: rule.Pos.X + p1.X, Y: rule.Pos.Y + p1.Y}
					fixed++
				}
				if ok0 && !ok1 {
					known[rule.Ids[1]] = std.Point{X: p0.X - rule.Pos.X, Y: p0.Y - rule.Pos.Y}
					fixed++
				}
			case OpMid:
				p0, ok0 := known[rule.Ids[0]]
				p1, ok1 := known[rule.Ids[1]]
				p2, ok2 := known[rule.Ids[2]]

				if !ok0 && ok1 && ok2 {
					known[rule.Ids[0]] = std.Point{X: (p1.X + p2.X) >> 1, Y: (p1.Y + p2.Y) >> 1}
					fixed++
				}
				if ok0 && !ok1 && ok2 {
					// (a+b)/2 = c => 2*c-b
					known[rule.Ids[1]] = std.Point{X: 2*p0.X - p2.X, Y: 2*p0.Y - p2.Y}
					fixed++
				}
				if ok0 && ok1 && !ok2 {
					// (a+b)/2 = c => 2*c-b
					known[rule.Ids[2]] = std.Point{X: 2*p0.X - p1.X, Y: 2*p0.Y - p1.Y}
					fixed++
				}
			}
		}
		if fixed == 0 {
			break
		}
	}

	if p, ok := known["X"]; ok {
		// worth trying :)
		return fmt.Sprintf("%d,%d", p.X, p.Y)
	}

	// map all nodes to columns
	colMap := make(map[string]int, len(rules))
	for _, rule := range rules {
		for _, node := range rule.Ids {
			if _, ok := known[node]; ok {
				continue
			}
			if _, ok := colMap[node]; !ok {
				colMap[node] = len(colMap)
			}
		}
	}

	cols := len(colMap)

	// build up the matrix, skip rules with no unknown variables
	var mData, bxData, byData []float64
	for _, rule := range rules {
		var factor []float64
		var bx, by float64

		switch rule.Op {
		case OpSet:
			factor = []float64{1}
			bx, by = float64(rule.Pos.X), float64(rule.Pos.Y)
		case OpRel:
			// A - B = delta
			factor = []float64{1, -1}
			bx, by = float64(rule.Pos.X), float64(rule.Pos.Y)
		case OpMid:
			// 2A - B - C = 0
			factor = []float64{2, -1, -1}
		}

		row := make([]float64, cols)
		skip := true
		for i, node := range rule.Ids {
			if p, ok := known[node]; ok {
				bx -= factor[i] * float64(p.X)
				by -= factor[i] * float64(p.Y)
			} else {
				row[colMap[node]] += factor[i]
				skip = false
			}
		}

		if skip {
			// no unknowns
			continue
		}

		mData = append(mData, row...)
		bxData = append(bxData, bx)
		byData = append(byData, by)
	}

	rows := len(bxData)

	M := mat.NewDense(rows, cols, mData)
	bx := mat.NewVecDense(rows, bxData)
	by := mat.NewVecDense(rows, byData)

	var solX, solY mat.Dense

	if err := solX.Solve(M, bx); err != nil {
		log.Fatalf("failed to solve for x: %v", err)
	}

	if err := solY.Solve(M, by); err != nil {
		log.Fatalf("failed to solve for y: %v", err)
	}

	index := colMap["X"]
	x := int(math.Round(solX.At(index, 0)))
	y := int(math.Round(solY.At(index, 0)))

	return fmt.Sprintf("%d,%d", x, y)
}

func main() {
	std.Run(parse, part1, part2)
}
