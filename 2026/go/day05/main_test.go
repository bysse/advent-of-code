package main

import (
	"testing"

	"aoc2026/std"
)

// Set to the example answers (int or string); 0 or "" skips the test.
const want1, want2 = 4268, 35332647

func TestPart1(t *testing.T) { std.Check(t, "test.txt", parse, part1, want1) }

func TestPart2(t *testing.T) { std.Check(t, "test.txt", parse, part2, want2) }

func BenchmarkDay(b *testing.B) { std.Bench(b, "input.txt", parse, part1, part2) }

func TestReplace(t *testing.T) {
	v := evaluate(5, Button{op: Replace, a: 0, b: 9})
	if v != 5 {
		t.Errorf("got %d, want %d", v, 9)
	}
}
