// Package acid says how much of a weak acid still has its proton.
package acid

import "math"

// region share
// Share gives the share of a weak acid that still has its proton, from 0 to 1.
func Share(pH, pKa float64) float64 {
	return 1 / (1 + math.Pow(10, pH-pKa))
}

// endregion
