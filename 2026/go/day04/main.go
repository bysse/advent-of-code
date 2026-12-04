package main

import (
	"aoc2026/std"
	"slices"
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

func searchOp(code []byte) int {
	for i := 1; i < len(code); i++ {
		if verifyCode(code, i) {
			return i
		}
	}
	return len(code)
}

func verifyCode(code []byte, size int) bool {
	op := slices.Clone(code[:size])
	i := size
	j := 0

	for i < len(code) {
		if code[i] != op[j] {
			if op[j] == '?' {
				op[j] = code[i]
			} else if code[i] != '?' {
				return false
			}
		}
		i++
		j++
		if j >= size {
			j = 0
		}
	}

	return true
}

func part2(in Input) int {
	code := []byte(strings.ReplaceAll(in, "\n", ""))
	return searchOp(code)
}

func main() {
	std.Run(parse, part1, part2)
}
