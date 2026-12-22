// Package model plays atoms in a box that push each other when they touch and pull each other when they are near, with
// the valley of P1 Section 14.2. README.md has the formulas and the errors.
//
// Inside the package a length is in units of the distance at the lowest point of the valley, and an energy in units of
// its depth.
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

const (
	R        = 8.31446261815324e-3 // kJ/(mol K)
	Avogadro = 6.02214076e23

	// Depth in kJ/mol and Bottom in pm are the valley of two argon atoms in the text.
	Depth  = 1.19
	Bottom = 376

	// Reach is the longest distance at which the game counts a pair, 3 sigma. The rest is added as for an even crowd.
	Reach = 2.6726961541
)

var (
	errValley = errors.New("want a valley of 0.01 to 100 kJ/mol at 50 to 2000 pm")
	errState  = errors.New("want 1 to 1000 atoms, a temperature from 0.3 to 100 valleys, and at least 0.6 of a cube of the valley's width for each atom")
)

// Valley is the energy of two round molecules against their distance.
type Valley struct{ Depth, Bottom float64 }

func (v Valley) Check() error {
	if !(v.Depth >= 0.01 && v.Depth <= 100 && v.Bottom >= 50 && v.Bottom <= 2000) {
		return errValley
	}
	return nil
}

// Heat is RT over the depth of the valley.
func (v Valley) Heat(kelvin float64) float64 { return R * kelvin / v.Depth }

// Cube is the room in litres for a mole of atoms, when each atom has a cube with the edge Bottom.
func (v Valley) Cube() float64 { return Avogadro * math.Pow(v.Bottom*1e-11, 3) }

// Pair gives the energy of two atoms at the distance of which rr is the square, and what the pair adds to the pressure:
// the part of the push and the part of the pull, both positive.
func Pair(rr float64) (e, push, pull float64) {
	s := 1 / (rr * rr * rr)
	return s*s - 2*s, 12 * s * s, 12 * s
}

// Thin gives the first step away from the law, in cubes for each atom: in a thin gas pV/RT = 1 + (push - pull)/room.
// It is the second virial coefficient, cut into the part of the pushes and the part of the pulls.
func Thin(heat float64) (push, pull float64) {
	f := func(rr, weight float64) (float64, float64) {
		e, p, q := Pair(rr)
		b := weight * math.Exp(-e/heat)
		return b * p, b * q
	}
	const n = 2000 // steps of the rule of Simpson, for the wall from 0.3 to 1 and for the tail in 1/r
	add := func(from, to float64, g func(x float64) (float64, float64)) {
		h := (to - from) / n
		for i := 0; i <= n; i++ {
			w := 2.0
			if i%2 == 1 {
				w = 4
			}
			if i == 0 || i == n {
				w = 1
			}
			p, q := g(from + h*float64(i))
			push += w * h / 3 * p
			pull += w * h / 3 * q
		}
	}
	add(0.3, 1, func(x float64) (float64, float64) { return f(x*x, x*x) })
	add(0, 1, func(y float64) (float64, float64) {
		if y == 0 {
			return 0, 0
		}
		return f(1/(y*y), 1/(y*y*y*y))
	})
	c := 2 * math.Pi / (3 * heat)
	return c * push, c * pull
}

// Cancel is the temperature, as Heat, at which pushes and pulls cancel in a thin gas.
func Cancel() float64 {
	lo, hi := 1.0, 10.0
	for range 60 {
		mid := (lo + hi) / 2
		if p, q := Thin(mid); p < q {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// Box is a cube of atoms that repeats itself on all sides, at a fixed temperature.
type Box struct {
	Side, Heat, Cut float64
	Places          [][3]float64
	Energy          float64 // of all pairs within Cut
	Push, Pull      float64 // the two parts of the pressure from these pairs
	Stride          float64 // the longest move along each axis
	Tried, Moved    int
	draw            func() float64
}

// New puts n atoms on a grid with some places empty. Room is in cubes for each atom. The same seed and run give the same
// game.
func New(n int, room, heat float64, seed, run uint64) (*Box, error) {
	if n < 1 || n > 1000 || !(room >= 0.6 && room <= 1e6) || !(heat >= 0.3 && heat <= 100) {
		return nil, errState
	}
	rnd := stat.Rand(seed, run)
	side := math.Cbrt(float64(n) * room)
	edge := int(math.Ceil(math.Cbrt(float64(n)) - 1e-9))
	places := make([][3]float64, 0, n)
	for _, k := range rnd.Perm(edge * edge * edge)[:n] {
		d := side / float64(edge)
		places = append(places, [3]float64{d * (float64(k%edge) + 0.5), d * (float64(k/edge%edge) + 0.5), d * (float64(k/edge/edge) + 0.5)})
	}
	b := At(places, side, heat, math.Min(Reach, side/2))
	b.draw = rnd.Float64
	b.Stride = side / 4
	return b, nil
}

// At is a box with atoms at given places, which it brings into the box.
func At(places [][3]float64, side, heat, cut float64) *Box {
	b := &Box{Side: side, Heat: heat, Cut: cut, Places: places}
	for i := range places {
		for k := range 3 {
			places[i][k] = b.inside(places[i][k])
		}
	}
	b.count()
	return b
}

func (b *Box) inside(x float64) float64 {
	x -= b.Side * math.Floor(x/b.Side)
	if x >= b.Side { // a tiny negative x can end here
		x = 0
	}
	return x
}

// one gives the energy and the two parts of the pressure of atom i at p with the atoms from first on.
func (b *Box) one(i int, p [3]float64, first int) (e, push, pull float64) {
	half, cc := b.Side/2, b.Cut*b.Cut
	for j := first; j < len(b.Places); j++ {
		if j == i {
			continue
		}
		// The way to the nearest picture of the other atom.
		q := &b.Places[j]
		x, y, z := math.Abs(p[0]-q[0]), math.Abs(p[1]-q[1]), math.Abs(p[2]-q[2])
		if x > half {
			x = b.Side - x
		}
		if y > half {
			y = b.Side - y
		}
		if z > half {
			z = b.Side - z
		}
		if rr := x*x + y*y + z*z; rr < cc {
			u, v, w := Pair(rr)
			e, push, pull = e+u, push+v, pull+w
		}
	}
	return e, push, pull
}

// count adds up all pairs again.
func (b *Box) count() {
	b.Energy, b.Push, b.Pull = 0, 0, 0
	for i, p := range b.Places {
		e, v, w := b.one(i, p, i+1)
		b.Energy, b.Push, b.Pull = b.Energy+e, b.Push+v, b.Pull+w
	}
}

// Round tries to move each atom once, by the rule of Metropolis.
func (b *Box) Round() {
	for i, p := range b.Places {
		q := p
		for k := range 3 {
			q[k] = b.inside(q[k] + b.Stride*(2*b.draw()-1))
		}
		b.Tried++
		e, v, w := b.one(i, q, 0)
		e0, v0, w0 := b.one(i, p, 0)
		if e > e0 && b.draw() >= math.Exp((e0-e)/b.Heat) {
			continue
		}
		b.Moved++
		b.Places[i] = q
		b.Energy, b.Push, b.Pull = b.Energy+e-e0, b.Push+v-v0, b.Pull+w-w0
	}
}

// Settle plays rounds that are not counted. On the way it changes the stride, so that about half of the moves succeed.
func (b *Box) Settle(rounds int) {
	for r := range rounds {
		b.Round()
		if r%10 == 9 {
			f := 1.1
			if 2*b.Moved < b.Tried {
				f = 1 / f
			}
			b.Stride = math.Min(b.Stride*f, b.Side/2)
			b.Tried, b.Moved = 0, 0
		}
	}
	b.count()
}

// Parts gives what the pushes add to pV/RT and what the pulls take away, for the places as they are now. The pairs
// beyond Cut are counted as an even crowd.
func (b *Box) Parts() (push, pull float64) {
	n := float64(len(b.Places))
	dense := n / (b.Side * b.Side * b.Side)
	c3 := b.Cut * b.Cut * b.Cut
	return (b.Push/n + 8*math.Pi*dense/(3*c3*c3*c3)) / (3 * b.Heat), (b.Pull/n + 8*math.Pi*dense/c3) / (3 * b.Heat)
}

// Hold is the energy for each atom, with the pairs beyond Cut, in depths of the valley.
func (b *Box) Hold() float64 {
	n := float64(len(b.Places))
	dense := n / (b.Side * b.Side * b.Side)
	c3 := b.Cut * b.Cut * b.Cut
	return b.Energy/n + 2*math.Pi*dense*(1/(9*c3*c3*c3)-2/(3*c3))
}

// Reading is the mean over many rounds, with the error of the mean.
type Reading struct {
	Push, Pull float64 // the pushes lift pV/RT by Push, and the pulls lower it by Pull
	Z, ErrZ    float64 // pV/RT
	Hold, ErrH float64
}

const blocks = 20

// Read plays the rounds and takes the mean. The error comes from 20 parts of the run.
func (b *Box) Read(rounds int) Reading {
	var z, h, push, pull stat.Sample
	each := max(1, rounds/blocks)
	for range blocks {
		var p, q, e float64
		for range each {
			b.Round()
			v, w := b.Parts()
			p, q, e = p+v, q+w, e+b.Hold()
		}
		n := float64(each)
		push.Add(p / n)
		pull.Add(q / n)
		z.Add(1 + (p-q)/n)
		h.Add(e / n)
	}
	return Reading{Push: push.Mean(), Pull: pull.Mean(), Z: z.Mean(), ErrZ: z.Err(), Hold: h.Mean(), ErrH: h.Err()}
}
