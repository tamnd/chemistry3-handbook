// Package shapes turns a list of energies of shapes into shares, and says how probable it is that a search missed one.
package shapes

import "math"

// R is the gas constant in kJ/(mol K).
const R = 0.00831446261815324

// region missed

// Missed is the probability that a number of tries never ends in a shape
// that one try reaches with the probability p.
func Missed(p float64, tries int) float64 {
	return math.Pow(1-p, float64(tries))
}

// Tries is how many tries push this probability to the limit or lower.
func Tries(p, limit float64) int {
	return int(math.Ceil(math.Log(limit) / math.Log(1-p)))
}

// endregion

// region shares

// Shape has an energy in kJ/mol and the number of its equal copies.
type Shape struct {
	Energy float64
	Copies float64
}

// Shares gives the share of each shape at the temperature t in kelvin.
func Shares(list []Shape, t float64) []float64 {
	lowest := math.Inf(1)
	for _, s := range list {
		lowest = math.Min(lowest, s.Energy)
	}
	total := 0.0
	shares := make([]float64, len(list))
	for i, s := range list {
		shares[i] = s.Copies * math.Exp(-(s.Energy-lowest)/(R*t))
		total += shares[i]
	}
	for i := range shares {
		shares[i] /= total
	}
	return shares
}

// endregion

// region entropy

// Entropy of the shapes in J/(mol K).
func Entropy(list []Shape, t float64) float64 {
	sum := 0.0
	for i, w := range Shares(list, t) {
		if w > 0 {
			sum -= w * math.Log(w/list[i].Copies)
		}
	}
	return 1000 * R * sum
}

// endregion
