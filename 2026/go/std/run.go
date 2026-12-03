package std

import (
	"fmt"
	"os"
	"testing"
	"time"
)

// Answer is the type a puzzle part returns.
type Answer interface{ ~int | ~string }

// Run reads the input file (os.Args[1], default input.txt), parses it once and
// prints both answers with their timings. Parts must not mutate the parsed input.
func Run[T any, R1, R2 Answer](parse func(string) T, part1 func(T) R1, part2 func(T) R2) {
	path := "input.txt"
	if len(os.Args) > 1 {
		path = os.Args[1]
	}
	raw := Read(path)

	start := time.Now()
	in := parse(raw)
	fmt.Printf("Parse:          (%v)\n", time.Since(start))

	start = time.Now()
	a1 := part1(in)
	fmt.Printf("Part 1: %v  (%v)\n", a1, time.Since(start))

	start = time.Now()
	a2 := part2(in)
	fmt.Printf("Part 2: %v  (%v)\n", a2, time.Since(start))
}

// Check runs part on the parsed file at path and compares with want.
// A zero want (0 or "") skips the test.
func Check[T any, R Answer](t *testing.T, path string, parse func(string) T, part func(T) R, want R) {
	t.Helper()
	var zero R
	if want == zero {
		t.Skip("want not set")
	}
	if got := part(parse(Read(path))); got != want {
		t.Fatalf("got %v, want %v", got, want)
	}
}

// Bench benchmarks parse, each part on a pre-parsed input, and all three together.
// It skips when the file at path is missing or empty.
func Bench[T any, R1, R2 Answer](b *testing.B, path string, parse func(string) T, part1 func(T) R1, part2 func(T) R2) {
	data, err := os.ReadFile(path)
	if err != nil || len(data) == 0 {
		b.Skipf("no input in %s", path)
	}
	raw := Read(path)
	in := parse(raw)

	b.Run("parse", func(b *testing.B) {
		for b.Loop() {
			parse(raw)
		}
	})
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
	b.Run("all", func(b *testing.B) {
		for b.Loop() {
			in := parse(raw)
			part1(in)
			part2(in)
		}
	})
}
