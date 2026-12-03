package main

import (
	"aoc2026/std"
)

// Input is the parsed puzzle input, shared by both parts. Parts must not mutate it.
type Input = string

func parse(input string) Input {
	return input
}

// Parts may return int or string.
func part1(in Input) int {
	return 0
}

func part2(in Input) int {
	return 0
}

func main() {
	std.Run(parse, part1, part2)
}
