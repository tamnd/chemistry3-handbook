// Package born computes what a charged ball gains when it goes from empty
// space into a smooth liquid. Max Born used this picture for ions in water.
package born

import "math"

// The charge of a proton in C, the number of Avogadro in 1/mol, and the
// electric constant in F/m (CODATA 2022).
const (
	elementary = 1.602176634e-19
	avogadro   = 6.02214076e23
	electric   = 8.8541878188e-12
)

// pair is the energy of two elementary charges 1 pm apart, in kJ/mol.
const pair = avogadro * elementary * elementary / (4 * math.Pi * electric * 1e-12) / 1000

// region ball
// Gain is the change of the Gibbs energy in kJ/mol of a ball with the charge q
// (in elementary charges) and the radius r (in pm). It goes from empty space
// into a liquid with the relative permittivity eps.
func Gain(q, r, eps float64) float64 {
	charging := pair * q * q / (2 * r) // the work to charge it in empty space
	return charging * (1/eps - 1)
}

// endregion

// region radius
// Radius is the ball that would give the gain, in pm.
func Radius(q, gain, eps float64) float64 {
	return pair * q * q / (2 * gain) * (1/eps - 1)
}

// endregion

// Parts charges the ball in n equal portions and adds the work of each one.
// A portion comes to the charge that is already there.
func Parts(q, r, eps float64, n int) float64 {
	sum, portion := 0.0, q/float64(n)
	for i := range n {
		sum += pair * portion * float64(i) * portion / (eps * r)
	}
	return sum
}
