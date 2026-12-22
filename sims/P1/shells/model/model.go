// Package model computes the clouds of the electrons of one atom, from hydrogen to krypton. Each electron moves in the pull
// of the nucleus and in the steady push of the mean cloud of all of them, again and again, until the clouds make the push
// that made them. README.md has the equations.
package model

import (
	"errors"
	"math"
)

// The constants of CODATA 2022.
const (
	Hartree = 27.211386246 // eV
	Rydberg = Hartree / 2  // eV, the price of the electron of hydrogen around a nucleus that does not move
	Bohr    = 52.917721054 // pm
	Last    = 36           // the largest number of protons
)

// Symbols has the elements, by the number of protons.
var Symbols = []string{"", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar",
	"K", "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ga", "Ge", "As", "Se", "Br", "Kr"}

var (
	errBad  = errors.New("want 1 to 36 protons and at least one electron, but no more electrons than protons")
	errSlow = errors.New("the clouds do not settle")
)

// Room is one kind of orbital with the electrons in it.
type Room struct{ N, L, Count int }

// Name gives the room as 3s.
func (r Room) Name() string { return string(rune('0'+r.N)) + string("spd"[r.L]) }

// Config gives the rooms of an atom with z protons and count electrons, from the inside out. The atom is filled in the
// order of the table, with the two exceptions chromium and copper. An ion has lost the electrons with the largest n, and
// of these the ones with the largest l first.
func Config(z, count int) ([]Room, error) {
	if z < 1 || z > Last || count < 1 || count > z {
		return nil, errBad
	}
	rooms := []Room{{1, 0, 0}, {2, 0, 0}, {2, 1, 0}, {3, 0, 0}, {3, 1, 0}, {3, 2, 0}, {4, 0, 0}, {4, 1, 0}}
	left := z
	for _, i := range []int{0, 1, 2, 3, 4, 6, 5, 7} { // 4s before 3d
		rooms[i].Count = min(left, 4*rooms[i].L+2)
		left -= rooms[i].Count
	}
	if z == 24 || z == 29 {
		rooms[5].Count++
		rooms[6].Count--
	}
	for i := len(rooms) - 1; i >= 0; i-- { // the list goes up in n, and then in l
		gone := min(rooms[i].Count, z-count)
		rooms[i].Count -= gone
		z -= gone
	}
	var out []Room
	for _, r := range rooms {
		if r.Count > 0 {
			out = append(out, r)
		}
	}
	return out, nil
}

// Atom is an atom or an ion after its clouds have settled.
type Atom struct {
	Z, Count  int
	Spin      bool
	Grid      *Grid
	Rooms     []Room
	Level     [][2]float64 // hartree, for each room the level of the spin up and the spin down
	Kinetic   float64      // hartree
	Push      float64      // of all the clouds on each other
	Pull      float64      // of the nucleus
	Gas       float64      // exchange and correlation
	Rounds    int
	clouds    [][]float64 // for each room, the chance per unit of length of one electron
	all       []float64   // all electrons, per unit of length
	nearer    []float64   // the electrons nearer to the nucleus than r
	ownNearer [][]float64 // for each room, the part of one cloud nearer than r
}

// Total gives the energy of the atom in hartree: what it takes to pull all of it apart, with a minus sign.
func (a *Atom) Total() float64 { return a.Kinetic + a.Push + a.Pull + a.Gas }

// Step is the step of the grid in ln r. With it the energies are good to some millionths of a hartree.
const Step = 0.01

// Solve finds the clouds. With spin the electrons of one room take one place each before they pair, and equal spins keep
// out of each other's way. Without spin each room holds half of its electrons with each spin.
func Solve(z, count int, spin bool) (*Atom, error) { return SolveOn(z, count, spin, Step) }

// SolveOn is Solve with another step of the grid. The error goes as the fourth power of the step.
func SolveOn(z, count int, spin bool, step float64) (*Atom, error) {
	rooms, err := Config(z, count)
	if err != nil {
		return nil, err
	}
	g := NewGrid(z, step)
	n := len(g.R)
	a := &Atom{Z: z, Count: count, Spin: spin, Grid: g, Rooms: rooms, Level: make([][2]float64, len(rooms))}
	take := make([][2]float64, len(rooms)) // electrons with spin up and down
	paired := true
	for i, r := range rooms {
		up := min(float64(r.Count), float64(2*r.L+1))
		if !spin {
			up = float64(r.Count) / 2
		}
		take[i] = [2]float64{up, float64(r.Count) - up}
		paired = paired && take[i][0] == take[i][1]
		e := -float64(z*z) / float64(2*r.N*r.N)
		a.Level[i] = [2]float64{e / 2, e / 2}
	}
	spins := 2
	if paired { // both spins have the same clouds
		spins = 1
	}
	// the potential times r, for both spins in one list; at the start a nucleus behind a cloud of about the right size
	in := make([]float64, spins*n)
	for i := range in {
		r := g.R[i%n]
		x := r * math.Cbrt(float64(z)) / 0.8853
		in[i] = -(float64(z-count+1) + float64(count-1)/math.Pow(1+0.6*x, 2))
	}
	mix := mixer{depth: 6, part: 0.4}
	v := make([]float64, n)
	for a.Rounds = 1; a.Rounds <= 300; a.Rounds++ {
		// the clouds in this potential
		up, down := make([]float64, n), make([]float64, n)
		a.clouds = make([][]float64, len(rooms))
		levels, hold := 0.0, 0.0 // the sum of the levels, and the energy of the clouds in the potential
		for i, r := range rooms {
			a.clouds[i] = make([]float64, n)
			for s := range 2 {
				if take[i][s] == 0 && !(s == 1 && spins == 1) {
					a.Level[i][s] = math.NaN()
					continue
				}
				if s == 1 && spins == 1 {
					a.Level[i][1] = a.Level[i][0]
					continue
				}
				f := take[i][s]
				if spins == 1 {
					f *= 2
				}
				for j := range v {
					v[j] = in[s*n+j] / g.R[j]
				}
				e, u := g.orbital(v, r.N, r.L, a.Level[i][s])
				a.Level[i][s] = e
				levels += f * e
				for j, x := range u {
					d := f * x * x
					a.clouds[i][j] += d / float64(r.Count)
					hold += d * v[j] * g.R[j] * g.H
					switch {
					case spins == 1:
						up[j] += d / 2
						down[j] += d / 2
					case s == 0:
						up[j] += d
					default:
						down[j] += d
					}
				}
			}
		}
		a.all = make([]float64, n)
		over := make([]float64, n)
		for j := range a.all {
			a.all[j] = up[j] + down[j]
			over[j] = a.all[j] / g.R[j]
		}
		a.nearer = g.upTo(a.all)
		far := g.upTo(over)
		// the potential of these clouds, and the energies
		out := make([]float64, spins*n)
		a.Push, a.Pull, a.Gas = 0, 0, 0
		for j, r := range g.R {
			push := a.nearer[j]/r + far[n-1] - far[j]
			q := 1 / (4 * math.Pi * r * r)
			e, vu, vd := gas(up[j]*q, down[j]*q)
			w := a.all[j] * r * g.H
			a.Push += push / 2 * w
			a.Pull -= float64(z) / r * w
			a.Gas += e * w
			out[j] = -float64(z) + r*(push+vu)
			if spins == 2 {
				out[n+j] = -float64(z) + r*(push+vd)
			}
		}
		a.Kinetic = levels - hold
		worst := 0.0
		for j := range out {
			worst = math.Max(worst, math.Abs(out[j]-in[j]))
		}
		if worst < 1e-8 {
			a.ownNearer = make([][]float64, len(rooms))
			for i := range rooms {
				a.ownNearer[i] = g.upTo(a.clouds[i])
			}
			return a, nil
		}
		in = mix.next(in, out)
	}
	return nil, errSlow
}

// mixer takes the next guess from the last ones: the mixture of them whose error is smallest (Anderson 1965), with a part
// of that error added.
type mixer struct {
	depth   int
	part    float64
	in, err [][]float64
}

func (m *mixer) next(in, out []float64) []float64 {
	e := make([]float64, len(in))
	for i := range e {
		e[i] = out[i] - in[i]
	}
	m.in, m.err = append(m.in, in), append(m.err, e)
	if len(m.in) > m.depth {
		m.in, m.err = m.in[1:], m.err[1:]
	}
	k := len(m.in) - 1
	next := make([]float64, len(in))
	c := make([]float64, k)
	if k > 0 {
		// the normal equations of |e - sum c_i (e - e_i)|, with a little on the diagonal
		A := make([][]float64, k)
		dot := func(x, y func(i int) float64) float64 {
			s := 0.0
			for i := range e {
				s += x(i) * y(i)
			}
			return s
		}
		diff := func(j int) func(i int) float64 { return func(i int) float64 { return e[i] - m.err[j][i] } }
		for i := range A {
			A[i] = make([]float64, k+1)
			for j := range k {
				A[i][j] = dot(diff(i), diff(j))
			}
			A[i][i] *= 1 + 1e-10
			A[i][k] = dot(diff(i), func(i int) float64 { return e[i] })
		}
		c = gauss(A)
	}
	for i := range next {
		x, r := in[i], e[i]
		for j, q := range c {
			x -= q * (in[i] - m.in[j][i])
			r -= q * (e[i] - m.err[j][i])
		}
		next[i] = x + m.part*r
	}
	return next
}

// gauss solves a small set of linear equations; each row has the right side as its last number.
func gauss(a [][]float64) []float64 {
	n := len(a)
	x := make([]float64, n)
	for i := range n {
		p := i
		for j := i + 1; j < n; j++ {
			if math.Abs(a[j][i]) > math.Abs(a[p][i]) {
				p = j
			}
		}
		a[i], a[p] = a[p], a[i]
		if a[i][i] == 0 {
			return x // no help from the older rounds
		}
		for j := i + 1; j < n; j++ {
			f := a[j][i] / a[i][i]
			for k := i; k <= n; k++ {
				a[j][k] -= f * a[i][k]
			}
		}
	}
	for i := n - 1; i >= 0; i-- {
		x[i] = a[i][n]
		for j := i + 1; j < n; j++ {
			x[i] -= a[i][j] * x[j]
		}
		x[i] /= a[i][i]
	}
	return x
}

// Left gives the charge that pulls on an electron of a room when it is at the distance r (in a0): the protons less all
// the other electrons that are nearer to the nucleus.
func (a *Atom) Left(room int, r float64) float64 {
	return float64(a.Z) - a.at(a.nearer, r) + a.at(a.ownNearer[room], r)
}

// Cloud gives the chance per a0 to find an electron of a room at the distance r.
func (a *Atom) Cloud(room int, r float64) float64 { return a.at(a.clouds[room], r) }

// at takes a value between two places of the grid.
func (a *Atom) at(f []float64, r float64) float64 {
	x := math.Log(r/a.Grid.R[0]) / a.Grid.H
	if !(x > 0) {
		return f[0]
	}
	i := int(x)
	if i >= len(f)-1 {
		return f[len(f)-1]
	}
	x -= float64(i)
	return f[i]*(1-x) + f[i+1]*x
}

// Mean gives the charge that is left for an electron of a room, as the mean over its cloud.
func (a *Atom) Mean(room int) float64 {
	return a.Grid.sum(func(i int) float64 {
		return a.clouds[room][i] * (float64(a.Z) - a.nearer[i] + a.ownNearer[room][i])
	})
}

// Half gives the radius in a0 of the ball that holds a room's electron half of the time.
func (a *Atom) Half(room int) float64 {
	f := a.ownNearer[room]
	for i := 1; i < len(f); i++ {
		if f[i] >= 0.5 {
			return a.Grid.R[i-1] * math.Exp(a.Grid.H*(0.5-f[i-1])/(f[i]-f[i-1]))
		}
	}
	return math.NaN()
}

// Prices gives the energies in eV to take electrons away one after the other. Each is the difference of two atoms.
func Prices(z, take int, spin bool) ([]float64, error) {
	if take < 1 || take > z {
		return nil, errBad
	}
	a, err := Solve(z, z, spin)
	if err != nil {
		return nil, err
	}
	before := a.Total()
	var out []float64
	for k := 1; k <= take; k++ {
		after := 0.0
		if k < z {
			if a, err = Solve(z, z-k, spin); err != nil {
				return nil, err
			}
			after = a.Total()
		}
		out = append(out, Hartree*(after-before))
		before = after
	}
	return out, nil
}

// Climb gives the work in hartree against the pull that is left, from a place of the room's cloud out to the far distance,
// as the mean over the cloud.
func (a *Atom) Climb(room int) float64 {
	n := len(a.Grid.R)
	left := func(i int) float64 { return float64(a.Z) - a.nearer[i] + a.ownNearer[room][i] }
	w := make([]float64, n)
	w[n-1] = left(n-1) / a.Grid.R[n-1]
	for i := n - 2; i >= 0; i-- { // in ln r the integral of left/r^2 dr is that of left/r
		w[i] = w[i+1] + a.Grid.H/2*(left(i)/a.Grid.R[i]+left(i+1)/a.Grid.R[i+1])
	}
	return a.Grid.sum(func(i int) float64 { return a.clouds[room][i] * w[i] })
}
