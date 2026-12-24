// Put three floors under one small peak on the tail of a large one.
//
//	go run ./F5/cmd/06-floors
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
)

func main() {
	x := peaks.Times(6, 13, 0.02) // min
	large := peaks.Tailed(1.2*math.Exp(47.0/18), 7.6, 0.2, 0.6)
	for _, height := range []float64{2, 0.2} { // mV
		y := peaks.Sum(x, large, peaks.Bell(height, 10, 0.2))
		left, right := y[160], y[240]
		// region floors
		straight := peaks.Line(9.2, left, 10.8, right)
		level := peaks.Level(right)
		tail := func(x float64) float64 { return left * math.Exp(-(x-9.2)/0.6) }
		for _, floor := range []peaks.Floor{straight, level, tail} {
			area, err := peaks.Area(x, y, 9.2, 10.8, floor)
			if err != nil {
				fmt.Println(err)
				return
			}
			fmt.Printf("%7.2f", area)
		}
		// endregion
		fmt.Printf("   height %v, feet %.3f and %.3f, times %.2f and %.2f\n",
			height, left, right, x[160], x[240])
	}
}
