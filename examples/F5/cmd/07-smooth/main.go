// What smoothing does to a peak and to the noise.
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/transform"
)

// region main
func main() {
	peak, one := []float64{}, []float64{}
	for i := -60; i <= 60; i++ {
		x := float64(i) / 4 // the width sigma is 4 points
		peak = append(peak, math.Exp(-x*x/2))
		one = append(one, 0)
	}
	one[60] = 1 // a single reading of 1 among zeros
	for _, m := range []int{0, 2, 5, 10} {
		report("mean", m, transform.Mean(peak, m), transform.Mean(one, m))
		report("parabola", m, transform.Parabola(peak, m), transform.Parabola(one, m))
	}
}

// endregion

// report prints the height and the area of the smoothed peak, and the noise that is left. The smoothed 1 has the weights
// in it, and the noise is the root of the sum of their squares.
func report(name string, m int, peak, weights []float64) {
	height, area, squares := 0.0, 0.0, 0.0
	for i := range peak {
		height = max(height, peak[i])
		area += peak[i]
		squares += weights[i] * weights[i]
	}
	area = area / (4 * math.Sqrt(2*math.Pi)) // the area before
	fmt.Printf("%-8s %2d points: height %.3f area %.3f noise %.3f\n", name, 2*m+1, height, area, math.Sqrt(squares))
}
