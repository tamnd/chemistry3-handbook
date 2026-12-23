// Package plot turns numbers into places on a page, and writes a small picture with points and two axes.
package plot

import "math"

// region scale
// Scale gives the rule that puts lo at a and hi at b, on a straight line.
func Scale(lo, hi, a, b float64) func(float64) float64 {
	return func(v float64) float64 {
		return a + (v-lo)/(hi-lo)*(b-a)
	}
}

// endregion

// region ticks
// Ticks gives the round numbers from lo to hi. It takes the smallest step
// of 1, 2, 5, 10, 20, 50 and so on that needs no more than n of them.
func Ticks(lo, hi float64, n int) []float64 {
	ticks := []float64{}
	if !(lo < hi) || n < 2 {
		return ticks
	}
	unit := math.Pow(10, math.Floor(math.Log10((hi-lo)/float64(n))))
	for _, k := range []float64{1, 2, 5, 10, 20} {
		step := k * unit
		first := math.Ceil(lo/step-1e-9) + 0 // + 0 makes 0 of -0
		last := math.Floor(hi/step + 1e-9)
		if last-first+1 <= float64(n) {
			for i := first; i <= last; i++ {
				ticks = append(ticks, i*step)
			}
			return ticks
		}
	}
	return ticks
}

// endregion

// decimals says how many digits behind the point the numbers of an axis need, so that no two ticks have the same words.
func decimals(ticks []float64) int {
	if len(ticks) < 2 {
		return 3
	}
	step := ticks[1] - ticks[0]
	return int(math.Max(0, -math.Floor(math.Log10(step)+1e-9)))
}
