// The time of each copy that goes, in one cell, and of the last one in a thousand
// cells. The half-life is 10 minutes.
//
//	go run ./F5/cmd/10-last
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/dice"
)

func main() {
	const seed, cells, copies = 10, 1000, 30
	k := math.Ln2 / 10 // per minute
	if err := dice.Check(copies, k); err != nil {
		fmt.Println(err)
		return
	}
	fmt.Println("seed", seed)

	fmt.Print("one cell, minutes:")
	for _, t := range dice.Decay(copies, k, dice.New(seed)) {
		fmt.Printf(" %.1f", t)
	}
	fmt.Println()

	// region last
	r := dice.New(seed)
	half, last := []float64{}, []float64{}
	for i := 0; i < cells; i++ {
		times := dice.Decay(copies, k, r)
		half = append(half, times[14])
		last = append(last, times[29])
	}
	// endregion

	mean, spread := dice.MeanSpread(half)
	fmt.Printf("%d cells: half of the copies gone after %.2f min, spread %.2f\n", cells, mean, spread)
	mean, spread = dice.MeanSpread(last)
	fmt.Printf("%d cells: the last copy gone after %.1f min, spread %.1f\n", cells, mean, spread)
}
