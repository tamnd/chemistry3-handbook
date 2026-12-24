// Give one area longer and longer tails and look at the top, the height and the two halves.
//
//	go run ./F5/cmd/06-tail
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
)

func main() {
	x := peaks.Times(-8, 60, 0.001) // the width sigma is 1
	fmt.Println("tail   top at   height   asymmetry   height x width   area")
	for _, tail := range []float64{0, 0.5, 1, 2, 3} {
		if err := row(x, tail); err != nil {
			fmt.Println(err)
			return
		}
	}
}

// row prints one line of the table. The area of each peak is 100.
func row(x []float64, tail float64) error {
	zero := peaks.Level(0)
	y := peaks.Sum(x, peaks.Tailed(100, 0, 1, tail))
	// region tail
	top, height, err := peaks.Top(x, y, -8, 60, zero)
	if err != nil {
		return err
	}
	front, back, err := peaks.Halves(x, y, -8, 60, 0.1, zero)
	if err != nil {
		return err
	}
	left, right, err := peaks.Halves(x, y, -8, 60, 0.5, zero)
	if err != nil {
		return err
	}
	quick := 1.0645 * height * (left + right)
	// endregion
	area, err := peaks.Area(x, y, -8, 60, zero)
	if err != nil {
		return err
	}
	fmt.Printf("%4v %8.2f %8.2f %11.2f %16.1f %6.1f\n", tail, top, height, back/front, quick, area)
	return nil
}
