package main

import (
	"testing"

	"aoc2026/std"
)

// Set to the example answers (int or string); 0 or "" skips the test.
const want1, want2 = "dceacbed", "edebcaac"

func TestPart1(t *testing.T) { std.Check(t, "test.txt", parse, part1, want1) }

func TestPart2(t *testing.T) { std.Check(t, "test.txt", parse, part2, want2) }

func BenchmarkDay(b *testing.B) { std.Bench(b, "input.txt", parse, part1, part2) }
