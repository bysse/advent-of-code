package main

import (
	"aoc2026/std"
	"strings"
)

type Op int

const (
	Append = iota
	Mul
	Div
	Replace
	Octal
	Backspace
)

type Button struct {
	op Op
	a  int
	b  int
}

// Input is the parsed puzzle input, shared by both parts. Parts must not mutate it.
type Input = []Button

func parse(input string) Input {
	input = strings.ReplaceAll(input, "[", "")
	input = strings.ReplaceAll(input, "]", "")
	button := make([]Button, 0)
	for btn := range strings.SplitSeq(input, " ") {
		if len(btn) == 1 {
			button = append(button, Button{op: Append, a: int(btn[0] - '0')})
		} else if btn[0] == '*' {
			button = append(button, Button{op: Mul, a: int(btn[1] - '0')})
		} else if btn[0] == '/' {
			button = append(button, Button{op: Div, a: int(btn[1] - '0')})
		} else if btn == "oct" {
			button = append(button, Button{op: Octal})
		} else if btn == "bksp" {
			button = append(button, Button{op: Backspace})
		} else {
			button = append(button, Button{op: Replace, a: int(btn[0] - '0'), b: int(btn[3] - '0')})
		}
	}
	return button
}

// Parts may return int or string.
func part1(buttons Input) int {
	n1 := make(map[int]byte, 100)
	n2 := make(map[int]byte, 100)
	mm := [2]map[int]byte{n1, n2}
	r := 0
	w := 1
	mm[r][0] = 0
	for range 3 {
		clear(mm[w])

		for number := range mm[r] {
			for _, button := range buttons {
				value := evaluate(number, button)
				mm[w][value] = 1
			}
		}

		r, w = w, r
	}
	sum := 0
	for n := range mm[r] {
		sum += n
	}
	return sum
}

func part2(buttons Input) int {
	//return part2Old(buttons)
	//return part2WithArrays(buttons)
	return part2WithLookup(buttons)
}

func part2Old(buttons Input) int {
	n1 := make(map[int]byte, 1000)
	n2 := make(map[int]byte, 1000)
	mm := [2]map[int]byte{n1, n2}
	r := 0
	w := 1
	mm[r][0] = 0
	for range 50 {
		clear(mm[w])

		for number := range mm[r] {
			for _, button := range buttons {
				value := evaluate(number, button)
				if value < 10000 {
					mm[w][value] = 1
				}
			}
		}

		if len(mm[r]) == len(mm[w]) {
			break
		}

		r, w = w, r
	}
	sum := 0
	for n := range mm[r] {
		sum += n
	}
	return sum
}

func part2WithArrays(buttons Input) int {
	var seen [2][10000]bool
	n1, n2 := make([]int, 0, 10000), make([]int, 0, 10000)
	n1 = append(n1, 0)
	seen[0][0] = true

	r := 0
	for range 50 {
		w := 1 - r
		clear(seen[w][:])
		n2 = n2[:0]
		for _, number := range n1 {
			for _, button := range buttons {
				value := evaluate(number, button)
				if value < 10000 && !seen[w][value] {
					seen[w][value] = true
					n2 = append(n2, value)
				}
			}
		}

		if seen[r] == seen[w] {
			break
		}

		r = w
		n1, n2 = n2, n1
	}
	sum := 0
	for _, n := range n1 {
		sum += n
	}
	return sum
}

func part2WithLookup(buttons Input) int {
	var seen [2][10000]bool
	n1, n2 := make([]int, 0, 10000), make([]int, 0, 10000)
	n1 = append(n1, 0)
	seen[0][0] = true

	buttonCount := len(buttons)
	mapper := make([]int32, 10000*buttonCount)
	for v := range 10000 {
		for b, button := range buttons {
			mapper[v*buttonCount+b] = int32(evaluate(v, button))
		}
	}

	r := 0
	for range 50 {
		w := 1 - r
		clear(seen[w][:])
		n2 = n2[:0]
		for _, number := range n1 {
			from := number * buttonCount
			to := number*buttonCount + buttonCount
			for _, value := range mapper[from:to] {
				if value < 10000 && !seen[w][value] {
					seen[w][value] = true
					n2 = append(n2, int(value))
				}
			}
		}

		if seen[r] == seen[w] {
			break
		}

		r = w
		n1, n2 = n2, n1
	}
	sum := 0
	for _, n := range n1 {
		sum += n
	}
	return sum
}

func evaluate(number int, button Button) int {
	switch button.op {
	case Append:
		if number == 0 {
			return button.a
		}
		return number*10 + button.a
	case Mul:
		return number * button.a
	case Div:
		return number / button.a
	case Replace:
		return replace(number, button.a, button.b)
	case Octal:
		return octal(number)
	case Backspace:
		return number / 10
	default:
		panic("unhandled button op")
	}
}

func replace(n int, a int, b int) int {
	if n == 0 {
		if a == 0 {
			return b
		}
		return 0
	}
	result := 0
	for mul := 1; n > 0; mul *= 10 {
		d := n % 10
		if d == a {
			d = b
		}
		result += d * mul
		n /= 10
	}
	return result
}

func octal(n int) int {
	d0 := (n >> 0) & 7
	d1 := (n >> 3) & 7
	d2 := (n >> 6) & 7
	d3 := (n >> 9) & 7
	d4 := (n >> 12) & 7

	return d0 + d1*10 + d2*100 + d3*1000 + d4*10000
}

func main() {
	std.Run(parse, part1, part2)
}
