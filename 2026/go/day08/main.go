package main

import (
	"aoc2026/std"
	"math"
	"strings"
)

type Puzzle struct {
	Seed          string
	Start, Length int
}

type Input = Puzzle

func parse(input string) Input {
	lines := strings.Split(input, "\n")
	seed := strings.Split(lines[0], " ")[1]
	start := std.ParseInt(strings.Split(lines[1], " ")[2])
	length := std.ParseInt(strings.Split(lines[2], " ")[2])
	return Puzzle{Seed: seed, Start: start, Length: length}
}

func tri(n int64) int64 {
	return n * (n + 1) / 2
}

func irt(n int64) int64 {
	return int64((math.Sqrt(float64(1+8*n)) - 1) / 2)
}

func findChunk(offset, index int64) int64 {
	index -= offset
	if index < 0 {
		panic("index is negative")
	}

	start := irt(index)
	if tri(start) > index {
		for tri(start) > index {
			start--
		}
		return start
	}

	for tri(start) < index {
		start++
	}
	return start - 1
}

func findDigit(offset, index int64) int64 {
	for range 500 {
		iter0 := findChunk(offset, index)
		iter1 := iter0 + 1

		seq1 := offset + tri(iter1)
		delta := seq1 - (index - 1)

		if delta < 0 {
			panic("delta is negative")
		}

		index = iter0 + delta
		if index < offset {
			index--
			if index < 0 {
				index += offset
			}
			return index
		}
	}

	panic("invalid input")
}

func resolve(seed string, start32 int, length int) string {
	result := make([]uint8, 0, length)
	offset := int64(len(seed))
	start := int64(start32)
	for i := range length {
		index := findDigit(offset, start+int64(i))
		result = append(result, seed[index])
	}
	return string(result)
}

func part1(in Input) string {
	return resolve(in.Seed, in.Start, in.Length)
}

func part2(in Input) string {
	return resolve(in.Seed, in.Start+100000000000000, in.Length)
}

func main() {
	std.Run(parse, part1, part2)
}
