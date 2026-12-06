package std

import "strconv"

func ParseInt(s string) int {
	n, err := strconv.Atoi(s)
	if err != nil {
		panic("Failed to parse int " + s)
	}
	return n
}
