// Package states goes from one molecule to a mole: from an energy, a mass, constants of turning and a
// list of wavenumbers to the entropy, the enthalpy and the Gibbs energy of a gas.
package states

import "math"

// The constants of the SI, and what one wavenumber of 1/cm is worth.
const (
	planck    = 6.62607015e-34    // J s
	boltzmann = 1.380649e-23      // J/K
	avogadro  = 6.02214076e23     // 1/mol
	dalton    = 1.66053906892e-27 // kg
	light     = 2.99792458e10     // cm/s
	hartree   = 2625.4996         // kJ/mol
	R         = boltzmann * avogadro
	kelvin    = planck * light / boltzmann       // K for 1/cm
	joule     = planck * light * avogadro / 1000 // kJ/mol for 1/cm
)

// region flight

// Flight gives the entropy in J/(mol K) of a gas that only flies: mass in u, T in K, pressure in Pa.
func Flight(mass, T, pressure float64) float64 {
	wave := math.Pow(2*math.Pi*mass*dalton*boltzmann*T, 0.5) / planck
	room := boltzmann * T / pressure
	return R * (math.Log(wave*wave*wave*room) + 2.5)
}

// endregion

// region turn

// Turn gives the entropy of turning. A line of atoms has one constant, any other molecule has three,
// all in 1/cm. same is the number of turns that bring back the same picture.
func Turn(constants []float64, same int, T float64) float64 {
	steps := 1.0
	for _, b := range constants {
		steps *= T / (kelvin * b)
	}
	switch len(constants) {
	case 0: // an atom does not turn
		return 0
	case 1:
		return R * (math.Log(steps/float64(same)) + 1)
	}
	return R * (math.Log(math.Sqrt(math.Pi*steps)/float64(same)) + 1.5)
}

// endregion

// region shake

// Shake gives the entropy of one spring with this wavenumber in 1/cm.
func Shake(wave, T float64) float64 {
	x := kelvin * wave / T
	return R * (x/math.Expm1(x) - math.Log(-math.Expm1(-x)))
}

// endregion

// region mixed

// Free gives the entropy of a free turn whose moment belongs to the wave (Grimme 2012).
func Free(wave, T float64) float64 {
	const large = 1e-44 // kg m2, the moment is held under this value
	moment := planck / (8 * math.Pi * math.Pi * wave * light)
	moment = moment * large / (moment + large)
	states := math.Sqrt(8*math.Pow(math.Pi, 3)*moment*boltzmann*T) / planck
	return R * (math.Log(states) + 0.5)
}

// Mixed goes from the free turn to the spring. The two have equal weight at 100/cm.
func Mixed(wave, T float64) float64 {
	w := 1 / (1 + math.Pow(100/wave, 4))
	return w*Shake(wave, T) + (1-w)*Free(wave, T)
}

// endregion

// Zero gives the energy in kJ/mol that a spring keeps at 0 K, and Warm what it takes up from there to T.
func Zero(wave float64) float64 { return joule * wave / 2 }

// Warm gives the energy in kJ/mol that a spring takes up between 0 K and T.
func Warm(wave, T float64) float64 { return joule * wave / math.Expm1(kelvin*wave/T) }
