// Cut two peaks at the valley and compare the small area with the true one.
//
//	go run ./F5/cmd/06-cut
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
)

func main() {
	fmt.Println("small/large   Rs   valley at   share of the small area")
	for _, small := range []float64{1, 0.2, 0.05} {
		for _, rs := range []float64{0.75, 1.0, 1.25, 1.5} {
			// region cut
			second := 4 * rs // the distance of the tops, when sigma is 1
			x := peaks.Times(-6, second+6, 0.001)
			y := peaks.Sum(x, peaks.Bell(1, 0, 1), peaks.Bell(small, second, 1))
			valley, err := peaks.Valley(x, y, 0, second)
			if err != nil {
				fmt.Printf("%10v %5.2f   %v\n", small, rs, err)
				continue
			}
			behind, err := peaks.Area(x, y, valley, second+6, peaks.Level(0))
			// endregion
			if err != nil {
				fmt.Println(err)
				return
			}
			fmt.Printf("%10v %5.2f %9.2f   %.1f %%\n", small, rs, valley, 100*behind/(small*2.5066283))
		}
	}
	// the same small peak behind a large one with a tail
	x := peaks.Times(-6, 30, 0.001)
	y := peaks.Sum(x, peaks.Tailed(2.5066283, 0, 1, 2), peaks.Bell(0.05, 8, 1))
	valley, err := peaks.Valley(x, y, 1.5, 8)
	if err != nil {
		fmt.Println(err)
		return
	}
	behind, err := peaks.Area(x, y, valley, 30, peaks.Level(0))
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Printf("with a tail: valley at %.2f, share of the small area %.0f %%\n", valley, 100*behind/(0.05*2.5066283))
}
