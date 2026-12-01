package main

import (
	"fmt"
	"os"

	"aoc2026/std"
)

func part1(input string) int {
	ids := std.Ints(input)
	countMap := make(map[int]int, len(ids))
	for _, id := range ids {
		countMap[id]++
	}

	top := std.IntMapTopN(countMap, 3)

	return top[0][0] * top[1][0] * top[2][0]
}

func part2(input string) int {
	ids := std.Ints(input)
	countMap := make(map[int]int, len(ids))
	for _, id := range ids {
		countMap[id]++
	}

	bottom := std.IntMapBottomN(countMap, 3)

	return bottom[0][0] * bottom[1][0] * bottom[2][0]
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
