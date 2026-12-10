package main

import (
	"aoc2026/std"
	"strings"
)

type Region struct {
	Data     [][]byte
	W        int
	H        int
	Robots   []std.Point
	Shelters []std.Point
}

// Input is the parsed puzzle input, shared by both parts. Parts must not mutate it.
type Input = []Region

func parse(input string) Input {
	regions := make([]Region, 0, 5)
	for region := range strings.SplitSeq(input, "\n\n") {
		data := make([][]byte, 0, 25)
		robots := make([]std.Point, 0, 10)
		shelters := make([]std.Point, 0, 10)

		for y, line := range strings.Split(region, "\n") {
			row := []byte(line)
			data = append(data, row)

			for x, ch := range row {
				switch ch {
				case '@':
					robots = append(robots, std.NewPoint(x, y))
					break
				case 'S':
					shelters = append(shelters, std.NewPoint(x, y))
					break
				}
			}
		}
		regions = append(regions, Region{Data: data, W: len(data[0]), H: len(data), Robots: robots, Shelters: shelters})
	}
	return regions
}

// Parts may return int or string.
func part1(regions Input) int {
	return 0
}

func part2(regions Input) int {
	return 0
}

func main() {
	std.Run(parse, part1, part2)
}
