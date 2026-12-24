// Find two heights from the sum of two bells whose places and widths are known.
//
//	go run ./F5/cmd/06-two
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
)

func main() {
	x := peaks.Times(-6, 8, 0.5)
	y := peaks.Sum(x, peaks.Bell(100, 0, 1), peaks.Bell(20, 2, 1))
	fmt.Printf("signal at the two tops: %.2f and %.2f\n", y[12], y[16])
	_, err := peaks.Valley(x, y, 0, 2)
	fmt.Println(err)
	// region two
	first := peaks.Sum(x, peaks.Bell(1, 0, 1))
	second := peaks.Sum(x, peaks.Bell(1, 2, 1))
	h1, h2, err := peaks.TwoHeights(y, first, second)
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Printf("heights %.2f and %.2f\n", h1, h2)
	// endregion
	for _, slip := range []float64{0.1, 0.2} { // the second shape comes too late
		late := peaks.Sum(x, peaks.Bell(1, 2+slip, 1))
		h1, h2, err = peaks.TwoHeights(y, first, late)
		if err != nil {
			fmt.Println(err)
			return
		}
		fmt.Printf("second shape %v late: %.2f and %.2f\n", slip, h1, h2)
	}
	_, _, err = peaks.TwoHeights(y, first, first)
	fmt.Println(err)
}
