// This program lays a straight line through a curve, for three lengths of a run.
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
)

func main() {
	for _, end := range []float64{0.5, 1, 2} {
		t, y := []float64{}, []float64{}
		for i := range 11 {
			t = append(t, end*float64(i)/10)
			y = append(y, math.Exp(-t[i]))
		}
		start, slope, r2, err := fit.Line(t, y)
		if err != nil {
			fmt.Println(err)
			return
		}
		fmt.Printf("to %.1f  line %.3f %+.3f t  r2 %.3f  misses", end, start, slope, r2)
		for i := 0; i < 11; i = i + 5 {
			fmt.Printf(" %+.3f", y[i]-start-slope*t[i])
		}
		fmt.Println()
	}
}
