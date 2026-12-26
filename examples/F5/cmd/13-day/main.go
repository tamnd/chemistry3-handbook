// Command 13-day finds the step of a history at which a number changed. The history is invented, and the two values are computed.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/near"
	"github.com/tamnd/chemistry3-handbook/examples/F5/rebuild"
)

func main() {
	// k_cat per second, as each of the ten steps would print it. In step 7 the first reading of
	// each run was left out, and the clock was not set back to zero.
	printed := []float64{918, 918, 918, 918, 918, 918, 838, 838, 838, 838}
	// region look
	good := func(step int) bool {
		k := printed[step-1]
		fmt.Printf("step %d: k_cat = %.0f\n", step, k)
		return near.Near(k, 918, 0.01)
	}
	step, looks := rebuild.FirstBad(10, good)
	fmt.Println("the number changed in step", step, "and it took", len(looks), "looks")
	// endregion
	for _, n := range []int{10, 100, 1000, 1000000} {
		most := 0
		for _, bad := range []int{1, n / 3, n / 2, n} {
			_, looks := rebuild.FirstBad(n, func(step int) bool { return step < bad })
			most = max(most, len(looks))
		}
		fmt.Println(n, "steps:", most, "looks")
	}
}
