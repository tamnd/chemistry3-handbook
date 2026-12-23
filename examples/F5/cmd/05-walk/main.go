// This program fits a decay with the plain walk, and it shows each step.
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
)

// region model
func fading(p []float64, t float64) float64 {
	return p[0] * math.Exp(-p[1]*t)
}

// slopeK says for each time how fast the curve rises when k grows.
func slopeK(p, t []float64) []float64 {
	slope := []float64{}
	for i := range t {
		slope = append(slope, -t[i]*fading(p, t[i]))
	}
	return slope
}

// endregion

// slopeHeight says for each time how fast the curve rises when the height grows.
func slopeHeight(p, t []float64) []float64 {
	slope := []float64{}
	for i := range t {
		slope = append(slope, math.Exp(-p[1]*t[i]))
	}
	return slope
}

// region one
// walkK changes only k. It stops when k does not move any more.
func walkK(t, y []float64, k float64) {
	for n := 1; n <= 60; n++ {
		p := []float64{1, k}
		step := fit.Share(slopeK(p, t), fit.Misses(fading, p, t, y))
		if math.Abs(step) < 0.0005 {
			return
		}
		k = k + step
		fmt.Printf("%2d  k %.3f\n", n, k)
	}
}

// endregion

// region two
// walkBoth changes the height and k. It stops when both do not move any more.
func walkBoth(t, y []float64, height, k float64) {
	for n := 1; n <= 60; n++ {
		p := []float64{height, k}
		slopes := map[int][]float64{0: slopeHeight(p, t), 1: slopeK(p, t)}
		step := fit.Step(slopes, fit.Misses(fading, p, t, y))
		if math.Abs(step[0]) < 0.0005 && math.Abs(step[1]) < 0.0005 {
			return
		}
		height, k = height+step[0], k+step[1]
		fmt.Printf("%2d  height %.3g  k %.3f\n", n, height, k)
	}
}

// endregion

func main() {
	fmt.Println("four points, only k, from 0.3")
	walkK([]float64{0, 1, 2, 3}, []float64{1, 0.6, 0.4, 0.2}, 0.3)

	t, y := []float64{}, []float64{}
	for i := range 21 {
		t = append(t, 0.2*float64(i))
		y = append(y, math.Exp(-t[i]))
	}
	for _, k := range []float64{0.3, 3, 6} {
		fmt.Println("only k, from", k)
		walkK(t, y, k)
	}
	for _, k := range []float64{0.3, 3, 6} {
		fmt.Println("height from 1 and k from", k)
		walkBoth(t, y, 1, k)
	}
	fmt.Println("the careful walk")
	for _, k := range []float64{0.3, 3, 6, 20, 300, 5000} {
		best, err := fit.Fit(fading, t, y, []float64{1, k})
		if err != nil {
			fmt.Println(err)
			continue
		}
		fmt.Printf("from %4.4g  steps %d  height %.4f  k %.4f ± %.2g\n",
			k, best.Steps, best.P[0], best.P[1], best.U[1])
	}
}
