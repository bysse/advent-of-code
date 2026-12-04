package main

import (
	"aoc2026/std"
	"strings"
)

// Input is the parsed puzzle input, shared by both parts. Parts must not mutate it.
type Input = string

func parse(input string) Input {
	return input
}

// Parts may return int or string.
func part1(in Input) int {
	count := 0
	for code := range strings.SplitSeq(in, "\n") {
		count += searchOp([]byte(code))
	}
	return count
}

func part2(in Input) int {
	code := []byte(strings.ReplaceAll(in, "\n", ""))
	return searchOp(code)
}

func searchOp(code []byte) int {
	op := make([]byte, len(code))

Outer:
	for size := 1; size < len(code); size++ {
		copy(op, code[:size])
		i, j := size, 0

		for i < len(code) {
			if code[i] != op[j] {
				if op[j] == '?' {
					op[j] = code[i]
				} else if code[i] != '?' {
					continue Outer
				}
			}
			i++
			j++
			if j >= size {
				j = 0
			}
		}

		return size
	}
	return len(code)
}

func main() {
	std.Run(parse, part1, part2)
}
