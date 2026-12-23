package bottle

import (
	"fmt"
	"math"
)

// Davies gives the lg of the activity coefficient of an ion with one charge, at 25 °C.
// For an ion with the charge z, multiply it by z times z. The strength is in mol/L.
func Davies(strength float64) float64 {
	root := math.Sqrt(strength)
	return -0.509 * (root/(1+root) - 0.3*strength)
}

// region salt
// SolveWithSalt is Solve with the rule of Davies for ions in salt water.
// It solves, finds the ionic strength, corrects the constants, and solves again
// until nothing moves.
func SolveWithSalt(species []Species, totals map[string]float64) (Result, error) {
	r, err := Solve(species, totals)
	if err != nil {
		return Result{}, err
	}
	for round := 0; round < 50; round++ {
		strength := Strength(species, r.Amounts)
		lg := Davies(strength)
		r, err = Solve(corrected(species, lg), totals)
		if err != nil {
			return Result{}, err
		}
		r.atPH = lg // a pH is read with the activity of H+, and H+ has one charge
		if math.Abs(Strength(species, r.Amounts)-strength) < 1e-9 {
			return r, nil
		}
	}
	return Result{}, fmt.Errorf("the ionic strength does not settle in 50 rounds")
}

// endregion

// corrected gives the list with constants for amounts in this salt water.
// The stones push the constant one way with their charges,
// and the species pulls it back with its own.
func corrected(species []Species, lg float64) []Species {
	charge := map[string]int{}
	for _, s := range species {
		charge[s.Name] = s.Charge
	}
	list := []Species{}
	for _, s := range species {
		squares := -s.Charge * s.Charge
		for stone, count := range s.Parts {
			squares = squares + count*charge[stone]*charge[stone]
		}
		s.LogK = s.LogK + lg*float64(squares)
		list = append(list, s)
	}
	return list
}
