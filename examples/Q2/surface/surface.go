// Package surface is the test surface of Müller and Brown: a hilly land with
// three valleys and two passes. It is no molecule. Its heights have no unit.
package surface

import "math"

// Place is a point of the map. The same pair of numbers also holds a slope or a step.
type Place struct{ X, Y float64 }

// Plus adds two pairs.
func (p Place) Plus(q Place) Place { return Place{p.X + q.X, p.Y + q.Y} }

// Times makes a pair k times as long.
func (p Place) Times(k float64) Place { return Place{k * p.X, k * p.Y} }

// Dot multiplies two pairs part by part and adds.
func (p Place) Dot(q Place) float64 { return p.X*q.X + p.Y*q.Y }

// Long is the length of a pair.
func (p Place) Long() float64 { return math.Hypot(p.X, p.Y) }

// region surface
// A hill is height * exp(a*u*u + b*u*v + c*v*v), with u = x - x0 and v = y - y0.
// With a height below zero it is a hollow.
type hill struct{ height, a, b, c, x0, y0 float64 }

var hills = []hill{
	{-200, -1, 0, -10, 1, 0},
	{-100, -1, 0, -10, 0, 0.5},
	{-170, -6.5, 11, -6.5, -0.5, 1.5},
	{15, 0.7, 0.6, 0.7, -1, 1},
}

// At gives the height of the land at a place, and the two slopes there.
func At(p Place) (height float64, slope Place) {
	for _, h := range hills {
		u, v := p.X-h.x0, p.Y-h.y0
		part := h.height * math.Exp(h.a*u*u+h.b*u*v+h.c*v*v)
		height += part
		slope.X += part * (2*h.a*u + h.b*v)
		slope.Y += part * (h.b*u + 2*h.c*v)
	}
	return height, slope
}

// endregion

// Bend gives the three curvatures at a place: along x, mixed, and along y.
func Bend(p Place) (xx, xy, yy float64) {
	for _, h := range hills {
		u, v := p.X-h.x0, p.Y-h.y0
		part := h.height * math.Exp(h.a*u*u+h.b*u*v+h.c*v*v)
		s, t := 2*h.a*u+h.b*v, h.b*u+2*h.c*v
		xx += part * (s*s + 2*h.a)
		xy += part * (s*t + h.b)
		yy += part * (t*t + 2*h.c)
	}
	return xx, xy, yy
}

// Main gives the two curvatures along the main directions, the smaller one first.
func Main(p Place) (small, large float64) {
	xx, xy, yy := Bend(p)
	middle, far := (xx+yy)/2, math.Hypot((xx-yy)/2, xy)
	return middle - far, middle + far
}
