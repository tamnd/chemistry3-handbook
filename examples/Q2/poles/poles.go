// Package poles makes a dipole moment from charges at the places of the atoms, and
// shares the electrons of two small matrices between atoms by halves.
package poles

import "math"

// Debye is the dipole moment of one elementary charge over one picometre, in D.
const Debye = 0.0480320

// region dipole

// Dipole adds up charge times place. The charges are in e, the places in pm, and the
// result is in D.
func Dipole(q []float64, at [][3]float64) (d [3]float64) {
	for i := range q {
		for c := range d {
			d[c] += Debye * q[i] * at[i][c]
		}
	}
	return d
}

// endregion

// Long gives the length of an arrow.
func Long(d [3]float64) float64 {
	return math.Sqrt(d[0]*d[0] + d[1]*d[1] + d[2]*d[2])
}

// region halves

// Halves gives the electrons of each atom by the rule of halves: the diagonal of PS,
// added up over the functions of the atom. The function m sits at the atom at[m].
func Halves(p, s [][]float64, at []int, atoms int) []float64 {
	n := make([]float64, atoms)
	for m := range p {
		for k := range p {
			n[at[m]] += p[m][k] * s[k][m]
		}
	}
	return n
}

// endregion

// Water gives the charge of the oxygen atom that makes the dipole moment d in D from
// three charges at the atoms of water, for a bond in pm and an angle in degrees.
func Water(d, bond, angle float64) float64 {
	return -d / (Debye * bond * math.Cos(angle*math.Pi/360))
}
