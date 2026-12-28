// Package doubt says how wrong a method is, from a list of errors.
package doubt

import (
	"math"
	"sort"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
)

// region four
// Four gives the mean error, the mean absolute error, the RMSE and the worst case.
func Four(d []float64) (me, mae, rms, worst float64) {
	n := float64(len(d))
	for _, e := range d {
		me += e / n
		mae += math.Abs(e) / n
		rms += e * e / n
		worst = max(worst, math.Abs(e))
	}
	return me, mae, math.Sqrt(rms), worst
}

// endregion

// region again
// Again draws many new lists from the errors d and takes the mean absolute error of each.
// It gives the two values between which 95 of 100 of them lie.
func Again(d []float64, seed, lists int) (low, high float64) {
	die := fit.Dice(seed)
	means := []float64{}
	for range lists {
		list := []float64{}
		for _, i := range fit.Draw(len(d), die) {
			list = append(list, d[i])
		}
		_, mae, _, _ := Four(list)
		means = append(means, mae)
	}
	sort.Float64s(means)
	return means[lists/40-1], means[lists-lists/40-1]
}

// endregion

// region next
// Next gives the middle and the half width of a range for the error of a new molecule.
// The number t is Student's factor for len(d)-1 free distances.
func Next(d []float64, t float64) (middle, half float64) {
	mean, s := fit.Scatter(d)
	return mean, t * s * math.Sqrt(1+1/float64(len(d)))
}

// endregion

// region leave
// Leave takes out one error after the other, makes the range from the others,
// and counts how often the range holds the one that was left out.
func Leave(d []float64, t float64) int {
	held := 0
	for i, e := range d {
		others := append(append([]float64{}, d[:i]...), d[i+1:]...)
		middle, half := Next(others, t)
		if math.Abs(e-middle) <= half {
			held++
		}
	}
	return held
}

// endregion
