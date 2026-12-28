// Package field has the terms of a small force field, one function for each. Lengths
// are in pm, angles in degrees, charges in charges of a proton, energies in kJ/mol.
package field

import "math"

// region spring

// Stretch gives the energy of a bond with the length r. The spring rests at r0,
// and k is in kJ/(mol pm²).
func Stretch(r, r0, k float64) float64 {
	return k * (r - r0) * (r - r0)
}

// Bend gives the energy of an angle. k is in kJ/(mol degree²).
func Bend(angle, angle0, k float64) float64 {
	return k * (angle - angle0) * (angle - angle0)
}

// endregion

// region twist

// Twist gives the energy of a turn about a bond. V has the three heights in kJ/mol.
// The turn is 180 degrees when the two ends point away from each other.
func Twist(angle float64, V [3]float64) float64 {
	a := angle * math.Pi / 180
	return V[0]/2*(1+math.Cos(a)) +
		V[1]/2*(1-math.Cos(2*a)) +
		V[2]/2*(1+math.Cos(3*a))
}

// endregion

// region pair

// Pair gives the energy of two atoms that share no bond. It is zero at r = size,
// and the lowest point is -depth.
func Pair(r, size, depth float64) float64 {
	s := math.Pow(size/r, 6)
	return 4 * depth * (s*s - s)
}

// endregion

// region charges

// Coulomb is the energy of two charges of a proton at 1 pm, in kJ/mol.
const Coulomb = 138935.458

// Charges gives the energy of two charges at the distance r.
func Charges(r, q1, q2 float64) float64 {
	return Coulomb * q1 * q2 / r
}

// endregion
