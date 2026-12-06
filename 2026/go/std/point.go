package std

import "math"

type Point struct {
	X, Y int
}

type FPoint struct {
	X, Y float64
}

func (p *Point) Add(x, y int) Point {
	p.X += x
	p.Y += y
	return *p
}

func (p *Point) Normalize() FPoint {
	x := float64(p.X)
	y := float64(p.Y)
	l := math.Sqrt(x*x + y*y)
	return FPoint{x / l, y / l}
}
