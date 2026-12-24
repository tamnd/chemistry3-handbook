// Print the worst error of the area of a bell for some steps between the readings.
//
//	go run ./F5/cmd/06-step
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/peaks"
)

func main() {
	fmt.Println("step in sigma   worst error of the area")
	for _, step := range []float64{1, 1.5, 2, 2.5, 3} {
		worst, err := peaks.Worst(step)
		if err != nil {
			fmt.Println(err)
			return
		}
		fmt.Printf("%13v   %.2f %%\n", step, 100*worst)
	}
}
