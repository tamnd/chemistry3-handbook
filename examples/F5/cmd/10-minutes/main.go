// One cell with 30 copies, in steps of one minute, beside the smooth curve. The
// half-life is 10 minutes.
//
//	go run ./F5/cmd/10-minutes
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/dice"
)

func main() {
	const seed = 10
	fmt.Println("seed", seed)

	// region minutes
	k := math.Ln2 / 10           // per minute
	chance := 1 - math.Exp(-k*1) // for a step of 1 minute
	left := dice.Steps(30, 60, chance, dice.New(seed))
	for t := 0; t <= 60; t = t + 10 {
		curve := 30 * math.Exp(-k*float64(t))
		fmt.Printf("%2d min: %2d left, curve %4.1f\n", t, left[t], curve)
	}
	// endregion
}
