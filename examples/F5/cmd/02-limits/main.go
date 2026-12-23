// Three tests without a table of answers: a limit that is known, a second way, and another order.
//
//	go run ./F5/cmd/02-limits
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/acid"
	"github.com/tamnd/chemistry3-handbook/examples/F5/near"
)

func main() {
	fmt.Println("the share of vinegar acid that has its proton, pKa 4.76")
	for _, pH := range []float64{-5.24, 2, 3.76, 4.76, 5.76, 7, 14.76} {
		fmt.Printf("%6.2f %.6f\n", pH, acid.Share(pH, 4.76))
	}

	// region ways
	halfLife := 5.0 // hours
	for _, time := range []float64{0, 5, 10, 12} {
		first := math.Pow(0.5, time/halfLife)
		second := math.Exp(-math.Log(2) * time / halfLife)
		fmt.Printf("%4.0f h  %.6f  %.6f  %v\n", time, first, second, near.Near(first, second, 1e-12))
	}
	// endregion
}
