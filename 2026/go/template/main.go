package main

import (
	"fmt"
	"os"

	"aoc2026/std"
)

func part1(input string) int {
	return 0
}

func part2(input string) int {
	return 0
}

func main() {
	path := "input.txt"
	if len(os.Args) > 1 {
		path = os.Args[1]
	}
	input := std.Read(path)
	fmt.Println("Part 1:", part1(input))
	fmt.Println("Part 2:", part2(input))
}
