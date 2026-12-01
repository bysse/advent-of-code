package std

import (
	"os"
	"regexp"
	"strconv"
	"strings"
)

func Read(path string) string {
	b, err := os.ReadFile(path)
	if err != nil {
		panic(err)
	}
	return strings.TrimRight(string(b), "\n")
}

func Lines(s string) []string {
	return strings.Split(s, "\n")
}

var integerPattern = regexp.MustCompile(`\d+`)

func Ints(s string) []int {
	var out []int
	for _, m := range integerPattern.FindAllString(s, -1) {
		n, _ := strconv.Atoi(m)
		out = append(out, n)
	}
	return out
}
