package main

import (
	"testing"

	"aoc2026/std"
)

// Set to the example answers; 0 skips the test.
const want1, want2 = 186276, 193050

func TestPart1(t *testing.T) {
	if want1 == 0 {
		t.Skip("want1 not set")
	}
	if got := part1(std.Read("test.txt")); got != want1 {
		t.Fatalf("got %d, want %d", got, want1)
	}
}

func TestPart2(t *testing.T) {
	if want2 == 0 {
		t.Skip("want2 not set")
	}
	if got := part2(std.Read("test.txt")); got != want2 {
		t.Fatalf("got %d, want %d", got, want2)
	}
}

func BenchmarkDay(b *testing.B) {
	in := std.Read("input.txt")

	b.Run("part1", func(b *testing.B) {
		for b.Loop() {
			part1(in)
		}
	})
	b.Run("part2", func(b *testing.B) {
		for b.Loop() {
			part2(in)
		}
	})
}
