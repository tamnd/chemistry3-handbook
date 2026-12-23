// This program fits the sum of two decays with one decay, and with four pairs of constants.
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
)

func main() {
	t, y := []float64{}, []float64{}
	for i := range 41 {
		t = append(t, 0.1*float64(i))
		y = append(y, 0.5*math.Exp(-t[i])+0.5*math.Exp(-2*t[i]))
	}
	one := func(p []float64, t float64) float64 { return p[0] * math.Exp(-p[1]*t) }
	best, err := fit.Fit(one, t, y, []float64{1, 1.5})
	if err != nil {
		fmt.Println(err)
		return
	}
	largest := 0.0
	for _, r := range fit.Misses(one, best.P, t, y) {
		largest = max(largest, math.Abs(r))
	}
	fmt.Printf("one decay: height %.3f  k %.3f  r2 %.4f  largest miss %.4f\n",
		best.P[0], best.P[1], fit.RSquare(y, best.Sum), largest)
	// region pairs
	slow, fast := []float64{0.9, 1, 1.1, 1.2}, []float64{1.8, 2, 2.3, 2.8}
	for n := range slow {
		two := func(p []float64, t float64) float64 {
			return p[0]*math.Exp(-slow[n]*t) + p[1]*math.Exp(-fast[n]*t)
		}
		best, err := fit.Fit(two, t, y, []float64{0.5, 0.5})
		if err != nil {
			fmt.Println(err)
			return
		}
		typical := math.Sqrt(best.Sum / float64(len(t)))
		fmt.Printf("k %.1f and %.1f: heights %.2f and %.2f  typical miss %.4f\n",
			slow[n], fast[n], best.P[0], best.P[1], typical)
	}
	// endregion
}
