package main

import (
	"aoc2026/std"
	"slices"
	"strings"
)

// Input is the parsed puzzle input, shared by both parts. Parts must not mutate it.
type Input = []string

func parse(input string) Input {
	return strings.Split(input, "\n")
}

func parsePoints(line string) []int {
	xs := make([]int, 0, 30)
	for x, ch := range line {
		if ch == '#' {
			xs = append(xs, x)
		}
	}
	return xs
}

func calcIntervals(xs []int) map[int][]int {
	iv := make(map[int][]int, len(xs))
	for i, x0 := range xs {
		for j := i + 1; j < len(xs); j++ {
			x1 := xs[j]
			size := x1 - x0
			if _, ok := iv[size]; !ok {
				iv[size] = make([]int, 0, 20)
			}
			iv[size] = append(iv[size], x0)
		}
	}
	return iv
}

// Parts may return int or string.
func part1(in Input) int {
	intervals := make(map[int]map[int][]int, len(in))
	squareCount := 0

	for y, line := range in {
		xs := parsePoints(line)
		if len(xs) == 0 {
			continue
		}

		// intervals
		iv := calcIntervals(xs)

		intervals[y] = iv

		for size, starts := range iv {
			y0 := y - size
			row0, ok := intervals[y0]
			if !ok {
				continue
			}
			rowX, ok := row0[size]
			if !ok {
				continue
			}

			for _, p2 := range starts {
				if slices.Contains(rowX, p2) {
					squareCount++
				}
			}

		}
	}
	return squareCount
}

func part2(in Input) int {
	points := make([][]int, 0, 150)

	h := len(in)
	//w := len(in[0])

	for _, line := range in {
		points = append(points, parsePoints(line))
	}

	squares := 0

	for y0, xs := range points {
		for _, x0 := range xs {

			for y1 := y0; y1 < min(h, x0+y0+1); y1++ {
				for _, x1 := range points[y1] {
					dx := x1 - x0
					if y1+dx >= h {
						break
					}
					if dx <= 0 {
						continue
					}
					dy := y1 - y0
					if y1+dx >= h || dy < 0 {
						continue
					}

					p2x := x1 - dy
					p2y := y1 + dx
					p3x := x0 - dy
					p3y := y0 + dx

					if in[p2y][p2x] != '#' || in[p3y][p3x] != '#' {
						continue
					}
					squares++
				}
			}

		}
	}

	return squares
}

func main() {
	std.Run(parse, part1, part2)
}
