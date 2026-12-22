package model

import "math"

// The energy of an even gas of electrons, which stands for the push that electrons save when they keep out of each
// other's way. Exchange has a formula. For correlation this is the fit of Vosko, Wilk and Nusair (1980) to exact
// computations, as the reference values of NIST use it.

type fit struct{ a, x0, b, c float64 }

var (
	paired = fit{0.0310907, -0.10498, 3.72744, 12.9352}
	single = fit{0.01554535, -0.32500, 7.06042, 18.0578}
	stiff  = fit{-1 / (6 * math.Pi * math.Pi), -0.0047584, 1.13107, 13.0045}
)

// at gives the fit and its slope for the distance rs.
func (p fit) at(rs float64) (e, slope float64) {
	x := math.Sqrt(rs)
	X, X0 := x*x+p.b*x+p.c, p.x0*p.x0+p.b*p.x0+p.c
	q := math.Sqrt(4*p.c - p.b*p.b)
	t, s := math.Atan(q/(2*x+p.b)), 2*x+p.b
	k := p.b * p.x0 / X0
	e = p.a * (math.Log(x*x/X) + 2*p.b/q*t - k*(math.Log((x-p.x0)*(x-p.x0)/X)+2*(p.b+2*p.x0)/q*t))
	d := p.a * (2/x - s/X - 4*p.b/(q*q+s*s) - k*(2/(x-p.x0)-s/X-4*(p.b+2*p.x0)/(q*q+s*s)))
	return e, d / (2 * x)
}

// gas gives the energy for each electron and the potential for both spins, where up and down electrons are in each unit
// of volume.
func gas(up, down float64) (energy, vup, vdown float64) {
	n := up + down
	if n < 1e-30 {
		return 0, 0, 0
	}
	vup, vdown = -math.Cbrt(6*up/math.Pi), -math.Cbrt(6*down/math.Pi)
	energy = 0.75 * (vup*up + vdown*down) / n

	rs, z := math.Cbrt(3/(4*math.Pi*n)), (up-down)/n
	const second = 1.7099209341613657 // f''(0) of the function f below
	den := 2*math.Cbrt(2) - 2
	a, b := math.Cbrt(1+z), math.Cbrt(1-z)
	f, df := (a*(1+z)+b*(1-z)-2)/den, 4./3*(a-b)/den
	p, dp := paired.at(rs)
	s, ds := single.at(rs)
	t, dt := stiff.at(rs)
	z3, z4 := z*z*z, z*z*z*z
	c := p + t*f/second*(1-z4) + (s-p)*f*z4
	drs := dp + dt*f/second*(1-z4) + (ds-dp)*f*z4
	dz := t/second*(df*(1-z4)-4*f*z3) + (s-p)*(df*z4+4*f*z3)
	common := c - rs/3*drs - z*dz
	return energy + c, vup + common + dz, vdown + common - dz
}
