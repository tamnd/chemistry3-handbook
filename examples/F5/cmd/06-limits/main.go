// Print which share of a peak lies between two limits, without a floor and with a floor from foot to foot.
//
//	go run ./F5/cmd/06-limits
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
)

func main() {
	x := peaks.Times(-6, 6, 0.01) // the width sigma is 1
	bell := peaks.Bell(1, 0, 1)
	y := peaks.Sum(x, bell)
	all, err := peaks.Area(x, y, -6, 6, peaks.Level(0))
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Println("limits   floor at zero   floor from foot to foot")
	for _, a := range []float64{1, 1.5, 2, 2.5, 3, 4} {
		zero, err := peaks.Area(x, y, -a, a, peaks.Level(0))
		if err != nil {
			fmt.Println(err)
			return
		}
		feet, err := peaks.Area(x, y, -a, a, peaks.Line(-a, bell(-a), a, bell(a)))
		if err != nil {
			fmt.Println(err)
			return
		}
		fmt.Printf("+-%-4v  %10.1f %%  %12.1f %%\n", a, 100*zero/all, 100*feet/all)
	}
}
