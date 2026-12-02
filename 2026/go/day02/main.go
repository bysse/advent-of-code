package main

import (
	"fmt"
	"maps"
	"os"
	"strings"

	"aoc2026/std"
)

var lookup = map[rune]int{
	'r': 0,
	'o': 1,
	'y': 2,
	'g': 3,
	'b': 4,
	'v': 5,
}

func distance(a, b int32) int {
	d := lookup[a] - lookup[b]
	if d <= 0 {
		d += 6
	}
	return d
}

func part1(input string) int {
	input = strings.TrimSpace(input)

	position := 0
	length := 0
	for _, ch := range input {
		np, ok := lookup[ch]
		if !ok {
			panic("invalid character '" + string(ch) + "'")
		}
		if np <= position {
			np += 6
		}
		length += np - position
		position = np % 6
	}
	return length
}

func part2(input string) int {
	input = strings.TrimSpace(input)
	count := make(map[rune]int)
	for _, ch := range input {
		count[ch]++
	}

	findBest := func(a rune, runes map[rune]int) (rune, int) {
		var mi rune
		md := 0
		for ch := range maps.Keys(runes) {
			d := distance(a, ch)
			if d > md {
				mi, md = ch, d
			}
		}
		return mi, md
	}

	length := 0
	a := 'r'

	for _ = range len(count) {
		b, d := findBest(a, count)
		length += d + 6*(count[b]-1)
		delete(count, b)
		a = b
	}
	return length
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
