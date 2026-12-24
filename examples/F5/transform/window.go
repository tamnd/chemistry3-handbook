package transform

import "math"

// region hann
// Hann makes both ends of a record soft. The weight is 1 in the middle
// and falls to 0 at the ends.
func Hann(readings []float64) []float64 {
	soft := []float64{}
	middle := float64(len(readings)) / 2
	for n, reading := range readings {
		away := (float64(n) - middle) / middle // from -1 to 1
		weight := 0.5 + 0.5*math.Cos(math.Pi*away)
		soft = append(soft, weight*reading)
	}
	return soft
}

// endregion
