package std

import (
	"cmp"
	"slices"
)

func IntTopN(data [][2]int, N int) [][2]int {
	byValue := func(a, b [2]int) int {
		return -cmp.Compare(a[1], b[1])
	}

	high := make([][2]int, 0)

	for _, row := range data {
		if len(high) < N {
			high = append(high, row)
		} else if high[N-1][1] < row[1] {
			high[N-1] = row
			slices.SortFunc(high, byValue)
		}
	}

	return high
}

func IntMapTopN(data map[int]int, N int) [][2]int {
	byValue := func(a, b [2]int) int {
		return -cmp.Compare(a[1], b[1])
	}

	high := make([][2]int, 0)

	for k, v := range data {
		if len(high) < N {
			high = append(high, [2]int{k, v})
			slices.SortFunc(high, byValue)
		} else if high[N-1][1] < v {
			high[N-1] = [2]int{k, v}
			slices.SortFunc(high, byValue)
		}
	}

	return high
}

func IntMapBottomN(data map[int]int, N int) [][2]int {
	byValue := func(a, b [2]int) int {
		return cmp.Compare(a[1], b[1])
	}

	high := make([][2]int, 0)

	for k, v := range data {
		if len(high) < N {
			high = append(high, [2]int{k, v})
			slices.SortFunc(high, byValue)
		} else if high[N-1][1] > v {
			high[N-1] = [2]int{k, v}
			slices.SortFunc(high, byValue)
		}
	}

	return high
}
