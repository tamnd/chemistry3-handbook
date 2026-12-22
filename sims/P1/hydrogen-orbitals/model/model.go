// Package model solves the wave equation of one electron round a centre, for the part that depends on the distance r. It
// uses the method of Numerov. Lengths are in units of the Bohr radius and energies in units of the Hartree energy, both for
// the reduced mass. It has no fmt, so that a WebAssembly bundle can use it.
//
// The wave function is u(r)/r times a function of the direction, and the second derivative of u is
// [l(l+1)/r^2 + 2(V - E)] u. Near the nucleus u changes fast and far away slowly, so the grid has equal steps in x = ln r.
// With u = sqrt(r) y the second derivative of y is [(l + 1/2)^2 + 2 r^2 (V - E)] y. No first derivative comes in, and this
// is what the method of Numerov needs.
package model

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Well is the pull of the centre: V = -Charge/sqrt(r^2 + Soft^2). With Soft = 0 it is a nucleus.
type Well struct {
	Charge, Soft float64
}

// V is the potential energy of the electron at the distance r.
func (w Well) V(r float64) float64 { return -w.Charge / math.Sqrt(float64(r*r)+float64(w.Soft*w.Soft)) }

// Orbital is one solution. P is u^2, the chance for each unit of distance, and its integral over r is 1. U starts above 0.
type Orbital struct {
	N, L   int
	Energy float64
	R, U   []float64
	Inside []float64 // the chance to be closer than R
	Kink   float64   // how much the two halves of y differ in slope where they meet; 0 for the exact energy
	step   float64
}

// shape fills g, the bracket of the equation for y.
func (w Well) shape(g, r []float64, l int, e float64) {
	b := (float64(l) + 0.5) * (float64(l) + 0.5)
	for i, x := range r {
		g[i] = b + float64(2*x*x*(w.V(x)-e))
	}
}

// first gives y at the first two points. Very near to a nucleus u grows as r^(l+1) (1 - Z r/(l+1)).
func (w Well) first(r []float64, l int, h float64) (a, b float64) {
	k := 0.0
	if w.Soft == 0 {
		k = w.Charge / float64(l+1)
	}
	return 1 - float64(k*r[0]), math.Exp((float64(l)+0.5)*h) * (1 - float64(k*r[1]))
}

// nodes goes outward to the last point and counts how often y goes through zero.
func nodes(g []float64, a, b, h float64) int {
	c, count := h*h/12, 0
	for i := 1; i+1 < len(g); i++ {
		next := (2*b*(1+float64(5*c*g[i])) - float64(a*(1-float64(c*g[i-1])))) / (1 - float64(c*g[i+1]))
		if next != 0 && (next < 0) != (b < 0) {
			count++
		}
		a, b = b, next
		if math.Abs(b) > 1e100 {
			a, b = a*1e-100, b*1e-100
		}
	}
	return count
}

// Solve gives the orbital with the numbers n and l, on a grid with that many points. In the well with a soft centre n is the
// number of nodes plus l + 1, as in the atom. It halves the range of energies: when the energy is too high, y has one node
// too many. Then it joins the way out and the way in at the place where the electron would turn back in a world without
// quantum mechanics, because beyond it each small error of the way out grows.
func (w Well) Solve(n, l, points int) (*Orbital, error) {
	if n < 1 || n > 10 || l < 0 || l >= n || points < 100 || points > 1000000 || !(w.Charge > 0) || !(w.Soft >= 0) || math.IsInf(w.Charge+w.Soft, 0) {
		return nil, errors.New("want n from 1 to 10, l from 0 to n - 1, 100 to 1,000,000 points, a charge above 0 and a soft centre of 0 or more")
	}
	far := float64(n*(2*n+25))/w.Charge + w.Soft
	for range 30 {
		o := w.solve(n, l, points, far)
		// The grid is long enough when y falls by many powers of ten from the turning point to its end.
		if o.Energy < 0 {
			turn := w.Charge / -o.Energy
			if math.Sqrt(-2*o.Energy)*(far-turn) > 18 {
				return o, nil
			}
		}
		far *= 1.4
	}
	return nil, errors.New("no level found")
}

func (w Well) solve(n, l, points int, far float64) *Orbital {
	near := 1e-6 / w.Charge
	h := math.Log(far/near) / float64(points-1)
	r, g := make([]float64, points), make([]float64, points)
	for i := range r {
		r[i] = near * math.Exp(h*float64(i))
	}
	a, b := w.first(r, l, h)
	// The level lies above that of the atom, and above the bottom of the well when it has one. A bound far below would be
	// wrong on a coarse grid, where the method makes nodes of its own when y grows too fast.
	lo, hi := -0.51*w.Charge*w.Charge/float64(n*n), 0.0
	if w.Soft > 0 {
		lo = max(lo, -w.Charge/w.Soft)
	}
	for range 100 {
		mid := lo + (hi-lo)/2
		if mid == lo || mid == hi {
			break
		}
		w.shape(g, r, l, mid)
		if nodes(g, a, b, h) > n-l-1 {
			hi = mid
		} else {
			lo = mid
		}
	}
	o := &Orbital{N: n, L: l, Energy: lo + (hi-lo)/2, R: r, step: h}
	w.shape(g, r, l, o.Energy)
	m := points - 3
	for m > 2 && g[m] > 0 {
		m--
	}
	c := h * h / 12
	y := make([]float64, points)
	y[0], y[1] = a, b
	for i := 1; i < m+1; i++ {
		y[i+1] = (2*y[i]*(1+float64(5*c*g[i])) - float64(y[i-1]*(1-float64(c*g[i-1])))) / (1 - float64(c*g[i+1]))
		if math.Abs(y[i+1]) > 1e100 {
			for j := range i + 2 {
				y[j] *= 1e-100
			}
		}
	}
	out := y[m+1]
	in := make([]float64, points)
	in[points-2] = 1e-200
	for i := points - 2; i > m; i-- {
		in[i-1] = (2*in[i]*(1+float64(5*c*g[i])) - float64(in[i+1]*(1-float64(c*g[i+1])))) / (1 - float64(c*g[i-1]))
		if math.Abs(in[i-1]) > 1e100 {
			for j := i - 1; j < points; j++ {
				in[j] *= 1e-100
			}
		}
	}
	f := y[m] / in[m]
	for i := m + 1; i < points; i++ {
		y[i] = in[i] * f
	}
	o.Kink = (out - y[m+1]) / (h * math.Abs(y[m]))

	// u^2 dr = y^2 r^2 dx. The function ends flat at both sides, so the sum of the trapezia is very good.
	o.U, o.Inside = make([]float64, points), make([]float64, points)
	sum, last := 0.0, 0.0
	for i, v := range y {
		p := float64(v * r[i] * v * r[i])
		if i > 0 {
			sum += (last + p) / 2 * h
		}
		o.Inside[i], last = sum, p
	}
	root := math.Sqrt(sum)
	if y[0] < 0 {
		root = -root
	}
	for i, v := range y {
		o.U[i], o.Inside[i] = v*math.Sqrt(r[i])/root, o.Inside[i]/sum
	}
	return o
}

// Nodes counts the spheres on which the wave is zero.
func (o *Orbital) Nodes() int {
	count, sign := 0, 0.0
	for _, u := range o.U {
		if math.Abs(u) < 1e-9 {
			continue
		}
		if sign*u < 0 {
			count++
		}
		sign = u
	}
	return count
}

// Peak gives the most common distance: the top of u^2, from a parabola through the three highest points.
func (o *Orbital) Peak() float64 {
	top := 1
	for i := 1; i+1 < len(o.U); i++ {
		if math.Abs(o.U[i]) > math.Abs(o.U[top]) {
			top = i
		}
	}
	a, b, c := o.U[top-1]*o.U[top-1], o.U[top]*o.U[top], o.U[top+1]*o.U[top+1]
	return o.R[top] * math.Exp(o.step*(a-c)/2/(a-2*b+c))
}

// Mean gives the mean distance.
func (o *Orbital) Mean() float64 {
	sum := 0.0
	for i, u := range o.U {
		sum += float64(u * u * o.R[i] * o.R[i] * o.step)
	}
	return sum
}

// At gives u and the chance to be closer than r, by a cubic through four points of the grid.
func (o *Orbital) At(r float64) (u, inside float64) {
	last := len(o.R) - 1
	if r <= o.R[0] {
		return o.U[0] * math.Pow(max(r, 0)/o.R[0], float64(o.L+1)), 0
	}
	if r >= o.R[last] {
		return 0, 1
	}
	x := math.Log(r/o.R[0]) / o.step
	i := min(max(int(x)-1, 0), last-3)
	x -= float64(i)
	w := [4]float64{-(x - 1) * (x - 2) * (x - 3) / 6, x * (x - 2) * (x - 3) / 2, -x * (x - 1) * (x - 3) / 2, x * (x - 1) * (x - 2) / 6}
	for k, f := range w {
		u += float64(f * o.U[i+k])
		inside += float64(f * o.Inside[i+k])
	}
	return u, min(max(inside, 0), 1)
}

// Distance gives the distance inside of which the electron is with the chance p.
func (o *Orbital) Distance(p float64) float64 {
	lo, hi := 0.0, o.R[len(o.R)-1]
	for range 60 {
		mid := (lo + hi) / 2
		if _, in := o.At(mid); in < p {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// angle gives the part of the wave that depends on the angle from the axis z, up to a factor: sin^m times the m-th
// derivative of the polynomial of Legendre, by the usual step from l to l + 1.
func angle(l, m int, cos float64) float64 {
	sin := math.Sqrt(max(0, 1-float64(cos*cos)))
	p := 1.0
	for range m {
		p *= sin
	}
	before := 0.0
	// With the factor (2m-1)!! left out: (k - m + 1) P(k+1) = (2k + 1) cos P(k) - (k + m) P(k-1).
	for k := m; k < l; k++ {
		p, before = (float64(float64(2*k+1)*cos*p)-float64(float64(k+m)*before))/float64(k-m+1), p
	}
	return p
}

// Dot is one place where the electron could be found, and the sign of the wave there.
type Dot struct {
	X, Y, Z float64
	Sign    int
}

// Dots draws places from the density of the orbital. The number m goes from -l to l: with m above 0 the wave has the factor
// cos(m phi) and with m below 0 sin(m phi), as in the pictures of p and d orbitals. For l = 1 the numbers 1, -1 and 0 give
// px, py and pz.
func (o *Orbital) Dots(m, count int, r *rand.Rand) ([]Dot, error) {
	k := max(m, -m)
	if k > o.L || count < 0 {
		return nil, errors.New("want m from -l to l and a number of dots of 0 or more")
	}
	top := 0.0
	const steps = 2000
	for i := range steps + 1 {
		top = max(top, math.Abs(angle(o.L, k, -1+2*float64(i)/steps)))
	}
	top *= 1.001 // the highest place can lie between two of the places looked at
	dots := make([]Dot, count)
	for i := range dots {
		d := o.Distance(r.Float64())
		var cos, a, phi, turn float64
		for {
			cos = 2*r.Float64() - 1
			a = angle(o.L, k, cos)
			if r.Float64()*top*top <= a*a { // the chance is the square of the wave
				break
			}
		}
		for {
			phi, turn = 2*math.Pi*r.Float64(), 1
			if m > 0 {
				turn = math.Cos(float64(k) * phi)
			} else if m < 0 {
				turn = math.Sin(float64(k) * phi)
			}
			if r.Float64() <= turn*turn {
				break
			}
		}
		u, _ := o.At(d)
		sin := math.Sqrt(max(0, 1-float64(cos*cos)))
		dots[i] = Dot{X: d * sin * math.Cos(phi), Y: d * sin * math.Sin(phi), Z: d * cos, Sign: 1}
		if u*a*turn < 0 {
			dots[i].Sign = -1
		}
	}
	return dots, nil
}
