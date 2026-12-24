// The first six numbers of the dice, for three seeds of which two are the same.
//
//	go run ./F5/cmd/10-seed
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/dice"
)

func main() {
	// region seeds
	for _, seed := range []uint64{10, 10, 11} {
		r := dice.New(seed)
		fmt.Print("seed ", seed, ":")
		for i := 0; i < 6; i++ {
			fmt.Printf(" %.4f", r.Float64())
		}
		fmt.Println()
	}
	// endregion
}
