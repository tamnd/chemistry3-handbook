// Package fit finds the numbers of a model that bring its curve close to given points.
package fit

import (
	"fmt"
	"math"
)

// region model
// Model gives the height of a curve at x, when the numbers of the curve are p.
type Model func(p []float64, x float64) float64

// endregion

// region sum
// Misses gives for each point how far it lies above the curve.
func Misses(f Model, p, x, y []float64) []float64 {
	r := []float64{}
	for i := range x {
		r = append(r, y[i]-f(p, x[i]))
	}
	return r
}

// Sum gives the sum of the squares of all misses.
func Sum(f Model, p, x, y []float64) float64 {
	s := 0.0
	for _, r := range Misses(f, p, x, y) {
		s = s + r*r
	}
	return s
}

// endregion

// changed gives a copy of p in which the number j is larger by h.
func changed(p []float64, j int, h float64) []float64 {
	q := append([]float64{}, p...)
	q[j] = q[j] + h
	return q
}

// region slopes
// slopes gives for each point how fast the curve rises there when the number j grows.
func slopes(f Model, p, x []float64, j int) []float64 {
	h := 1e-6*math.Abs(p[j]) + 1e-9
	more, less := changed(p, j, h), changed(p, j, -h)
	result := []float64{}
	for i := range x {
		result = append(result, (f(more, x[i])-f(less, x[i]))/(2*h))
	}
	return result
}

// endregion

// allSlopes gives the slopes of each number of the model.
func allSlopes(f Model, p, x []float64) map[int][]float64 {
	all := map[int][]float64{}
	for j := range p {
		all[j] = slopes(f, p, x, j)
	}
	return all
}

// region share
// Share says how often the list a must be taken to come as close to the list r as it can.
func Share(a, r []float64) float64 {
	above, below := 0.0, 0.0
	for i := range a {
		above = above + a[i]*r[i]
		below = below + a[i]*a[i]
	}
	if below == 0 {
		return 0 // no point feels this number
	}
	return above / below
}

// endregion

// region own
// without takes out of the list a all that the list b can do as well.
func without(a, b []float64) []float64 {
	n := Share(b, a)
	rest := []float64{}
	for i := range a {
		rest = append(rest, a[i]-n*b[i])
	}
	return rest
}

// own gives the slopes of the number j, without all that the other numbers can do as well.
func own(all map[int][]float64, j int) []float64 {
	mine := all[j]
	others := map[int][]float64{}
	for i := range len(all) {
		if i != j {
			other := all[i]
			for k := range len(others) {
				other = without(other, others[k])
			}
			mine = without(mine, other)
			others[len(others)] = other
		}
	}
	return mine
}

// endregion

// region step
// Step gives the next step of each number, from the slopes of all numbers and from the misses r.
func Step(all map[int][]float64, r []float64) []float64 {
	d := []float64{}
	for j := range len(all) {
		d = append(d, Share(own(all, j), r))
	}
	return d
}

// endregion

// Result is what a fit found.
type Result struct {
	P     []float64 // the numbers of the model
	U     []float64 // their standard uncertainties, from the scatter of the points round the curve
	Sum   float64   // the sum of the squares of the misses
	Steps int       // how many steps the walk had
}

// most is how many steps a walk may have.
const most = 200

// zero is the curve that is nothing at each x. Its sum of squares is the size of the points.
func zero(p []float64, x float64) float64 { return 0 }

// region fit
// Fit walks downhill from start until no step leads lower.
func Fit(f Model, x, y, start []float64) (Result, error) {
	if err := check(f, x, y, start); err != nil {
		return Result{}, err
	}
	p, s := start, Sum(f, start, x, y)
	size := Sum(zero, p, x, y)
	for n := range most {
		if err := felt(f, p, x); err != nil {
			return Result{}, err
		}
		q, sq := lower(f, p, x, y, s)
		if s-sq <= 1e-15*size {
			return Result{P: q, U: spread(f, q, x, sq), Sum: sq, Steps: n}, nil
		}
		p, s = q, sq
	}
	return Result{}, fmt.Errorf("after %d steps the walk still goes down; the numbers are now %.4g", most, p)
}

// endregion

// region lower
// lower makes one step. As long as the step leads uphill, it takes half of it.
func lower(f Model, p, x, y []float64, s float64) ([]float64, float64) {
	d := Step(allSlopes(f, p, x), Misses(f, p, x, y))
	for part := 1.0; part > 1e-9; part = part / 2 {
		q := []float64{}
		for j := range p {
			q = append(q, p[j]+part*d[j])
		}
		if sq := Sum(f, q, x, y); sq <= s {
			return q, sq
		}
	}
	return p, s // no part of the step leads lower
}

// endregion

// region spread
// spread gives the standard uncertainty of each number.
func spread(f Model, p, x []float64, s float64) []float64 {
	scatter := math.Sqrt(s / float64(len(x)-len(p)))
	all := allSlopes(f, p, x)
	u := []float64{}
	for j := range p {
		u = append(u, scatter/length(own(all, j)))
	}
	return u
}

// endregion

// length is the root of the sum of the squares.
func length(a []float64) float64 {
	s := 0.0
	for _, v := range a {
		s = s + v*v
	}
	return math.Sqrt(s)
}

// Tied says how strongly two numbers of a model with two numbers hang together: 0 for not at all,
// 1 or -1 when the points cannot tell them apart.
func Tied(f Model, p, x []float64) float64 {
	a, b := slopes(f, p, x, 0), slopes(f, p, x, 1)
	return -Share(a, b) * length(a) / length(b)
}

// check looks at the points and at the start before the walk begins.
func check(f Model, x, y, start []float64) error {
	switch {
	case len(x) != len(y):
		return fmt.Errorf("found %d values of x and %d values of y; each point needs one of both", len(x), len(y))
	case len(start) == 0:
		return fmt.Errorf("found no starting value; the model needs one for each of its numbers")
	case len(x) <= len(start):
		return fmt.Errorf("found %d points for %d numbers; at least %d points are needed", len(x), len(start), len(start)+1)
	}
	for i := range x {
		if miss := y[i] - f(start, x[i]); math.IsNaN(miss) || math.IsInf(miss, 0) {
			return fmt.Errorf("point %d (x = %v, y = %v): the curve or the point is no number at the start %v", i+1, x[i], y[i], start)
		}
	}
	return nil
}

// felt looks whether each number of the model still does something of its own at the points.
func felt(f Model, p, x []float64) error {
	all := allSlopes(f, p, x)
	for j := range p {
		if length(all[j]) == 0 {
			return fmt.Errorf("number %d of the model is %.4g now, and no point feels it; is there a better start?", j+1, p[j])
		}
		if length(own(all, j)) < 1e-7*length(all[j]) {
			return fmt.Errorf("number %d of the model is %.4g now, and the others can do all that it does; the points cannot tell them apart", j+1, p[j])
		}
	}
	return nil
}
