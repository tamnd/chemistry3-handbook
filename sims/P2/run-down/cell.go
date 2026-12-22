package main

import (
	"fmt"
	"math"
)

const (
	faraday = 96485.33212 // C/mol
	gas     = 8.314462618 // J/(mol K)
)

// half is a metal in a solution of its ion: the ion takes z electrons and becomes the metal. G is the Gibbs energy of
// formation of the ion in kJ/mol, from thermo/nbs270.yaml; that of the metal is zero.
type half struct {
	Name string
	Z    int
	G    float64
}

// The metals that the program knows. The test compares them with thermo/nbs270.yaml.
var halves = map[string]half{
	"Mg": {"Mg", 2, -454.8},
	"Al": {"Al", 3, -485},
	"Zn": {"Zn", 2, -147.06},
	"Fe": {"Fe", 2, -78.90},
	"Pb": {"Pb", 2, -24.43},
	"Cu": {"Cu", 2, 65.49},
	"Ag": {"Ag", 1, 77.11},
}

// potential is the standard potential in V.
func (h half) potential() float64 { return h.G * 1000 / (float64(h.Z) * faraday) }

// cell has the half that gives electrons on the left and the one that takes them on the right. C is the concentration
// of an ion at the start in mol/L and V the volume in L. R is all the resistance of the circuit in ohm.
type cell struct {
	Left, Right  half
	CL, CR       float64
	VL, VR, R, T float64
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// electrons is z of the balanced equation: nl M_left + nr ion_right -> nl ion_left + nr M_right.
func (c cell) electrons() (z, nl, nr int) {
	z = c.Left.Z * c.Right.Z / gcd(c.Left.Z, c.Right.Z)
	return z, z / c.Left.Z, z / c.Right.Z
}

func (c cell) standard() float64 { return c.Right.potential() - c.Left.potential() }

// lnK is the logarithm of the equilibrium constant.
func (c cell) lnK() float64 {
	z, _, _ := c.electrons()
	return float64(z) * faraday * c.standard() / (gas * c.T)
}

// state is what the wire and the two solutions have at one time. The concentration on the right is kept as its
// logarithm, because it falls through many powers of ten. The three numbers are integrated side by side, so that the
// count of electrons can be compared with the count of atoms.
type state struct {
	Charge float64 // C, through the wire so far
	Left   float64 // mol/L of the ion on the left
	LnR    float64 // ln of the mol/L of the ion on the right
}

func (s state) plus(h float64, d state) state {
	return state{s.Charge + h*d.Charge, s.Left + h*d.Left, s.LnR + h*d.LnR}
}

// lnQ is the logarithm of the reaction quotient.
func (c cell) lnQ(s state) float64 {
	_, nl, nr := c.electrons()
	return float64(nl)*math.Log(s.Left) - float64(nr)*s.LnR
}

// voltage is the Nernst equation, in V. It is written with ln K, so that it is zero at Q = K.
func (c cell) voltage(s state) float64 {
	z, _, _ := c.electrons()
	return gas * c.T / (float64(z) * faraday) * (c.lnK() - c.lnQ(s))
}

func (c cell) slope(s state) state {
	i := c.voltage(s) / c.R
	return state{i, i / (float64(c.Left.Z) * faraday * c.VL), -i / (float64(c.Right.Z) * faraday * c.VR * math.Exp(s.LnR))}
}

// step is one step of the classical Runge-Kutta method of order four.
func (c cell) step(s state, h float64) state {
	a := c.slope(s)
	b := c.slope(s.plus(h/2, a))
	d := c.slope(s.plus(h/2, b))
	e := c.slope(s.plus(h, d))
	return s.plus(h/6, state{a.Charge + 2*b.Charge + 2*d.Charge + e.Charge, a.Left + 2*b.Left + 2*d.Left + e.Left,
		a.LnR + 2*b.LnR + 2*d.LnR + e.LnR})
}

// pace is the rate in 1/s at which the fastest thing changes: the voltage by itself or one of the two ions.
func (c cell) pace(s state) float64 {
	zl, zr := float64(c.Left.Z), float64(c.Right.Z)
	left := 1 / (s.Left * c.VL * zl * zl)
	right := 1 / (math.Exp(s.LnR) * c.VR * zr * zr)
	d := c.slope(s)
	return max(gas*c.T/(faraday*faraday*c.R)*(left+right), math.Abs(d.LnR), math.Abs(d.Left)/s.Left)
}

// end is the voltage at which the cell counts as empty, in V.
const end = 1e-10

type moment struct {
	T float64 // s
	S state
}

// run follows the cell until its voltage is under `end`. Each step is `fine` of the time in which the fastest thing
// changes by a factor of e. It calls see after each step, and with the start.
func (c cell) run(fine float64, see func(moment)) (moment, error) {
	m := moment{0, state{0, c.CL, math.Log(c.CR)}}
	if !(c.CL > 0 && c.CR > 0 && c.VL > 0 && c.VR > 0 && c.R > 0 && c.T > 0) {
		return m, fmt.Errorf("the concentrations, the volumes, the resistance and the temperature must be positive")
	}
	if e := c.voltage(m.S); e <= end {
		return m, fmt.Errorf("the voltage at the start is %.4f V; exchange the two halves", e)
	}
	see(m)
	for n := 0; c.voltage(m.S) > end; n++ {
		if n > 10_000_000 {
			return m, fmt.Errorf("no end after %d steps", n)
		}
		h := fine / c.pace(m.S)
		m = moment{m.T + h, c.step(m.S, h)}
		see(m)
	}
	return m, nil
}
