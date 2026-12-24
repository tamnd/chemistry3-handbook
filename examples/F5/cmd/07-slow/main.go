// Fast waves that are read too seldom.
package main

import (
	"fmt"
	"math"
	"math/cmplx"

	"github.com/tamnd/chemistry3-handbook/examples/F5/transform"
)

// region main
func main() {
	for _, turns := range []float64{30, 60, 90, 130} {
		y := []complex128{}
		for n := 0; n < 100; n++ { // 100 readings in one second
			t := float64(n) / 100
			y = append(y, complex(math.Cos(2*math.Pi*turns*t), 0))
		}
		numbers := transform.Forward(y)
		best := 0
		for j := 0; j <= 50; j++ { // the second half is a mirror
			if cmplx.Abs(numbers[j]) > cmplx.Abs(numbers[best]) {
				best = j
			}
		}
		fmt.Println(turns, "turns per second look like", best)
	}
}

// endregion
