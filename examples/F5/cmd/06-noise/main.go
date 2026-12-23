// Print how uncertain an area is when each reading has noise.
//
//	go run ./F5/cmd/06-noise
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
)

func main() {
	area := 2.5066 // of a bell with height 1 and width sigma 1
	fmt.Println("step   strips   floor from 1 reading at each foot   from 10")
	for _, step := range []float64{0.05, 0.1, 0.2, 0.5, 1} {
		x := peaks.Times(-3, 3, step)
		// region noise
		strips := peaks.Noise(x, -3, 3, 0.01)     // noise: 1 percent of the height
		one := 6 * 0.01 / math.Sqrt(2)            // the floor rests on two readings
		ten := 6 * 0.01 / math.Sqrt(2*10)         // or on two means of ten readings
		withOne := math.Sqrt(strips*strips + one*one)
		withTen := math.Sqrt(strips*strips + ten*ten)
		// endregion
		fmt.Printf("%4v %6.2f %% %16.2f %% %22.2f %%\n",
			step, 100*strips/area, 100*withOne/area, 100*withTen/area)
	}
}
