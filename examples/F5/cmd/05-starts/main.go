// This program fits a wave from ten starting values of its frequency.
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
)

// region wave
// wave has two heights, p[0] and p[1], and the frequency p[2].
func wave(p []float64, t float64) float64 {
	turn := 2 * math.Pi * p[2] * t
	return p[0]*math.Sin(turn) + p[1]*math.Cos(turn)
}

// endregion

func main() {
	t, y := []float64{}, []float64{}
	for i := range 81 {
		t = append(t, 0.25*float64(i))
		y = append(y, math.Sin(math.Pi*t[i]))
	}
	// region ten
	starts := []float64{0.33, 0.37, 0.41, 0.42, 0.46, 0.48, 0.52, 0.56, 0.58, 0.62}
	for _, start := range starts {
		heights := func(p []float64, t float64) float64 {
			return wave([]float64{p[0], p[1], start}, t)
		}
		first, err := fit.Fit(heights, t, y, []float64{0, 0})
		if err != nil {
			fmt.Println(err)
			continue
		}
		best, err := fit.Fit(wave, t, y, []float64{first.P[0], first.P[1], start})
		if err != nil {
			fmt.Printf("from %.2f  %v\n", start, err)
			continue
		}
		fmt.Printf("from %.2f  to %.3f  S %.1f\n", start, best.P[2], best.Sum)
	}
	// endregion
}
