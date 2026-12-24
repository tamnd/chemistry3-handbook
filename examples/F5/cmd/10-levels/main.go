// The share of the upper of two levels, with a gap of one kT, and the shares of ten
// levels.
//
//	go run ./F5/cmd/10-levels
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/dice"
)

func main() {
	const seed = 10
	fmt.Println("seed", seed)

	// region share
	for moves := 100; moves <= 1000000; moves = moves * 10 {
		fmt.Printf("%7d moves: %.4f\n", moves, dice.Levels(1, moves, dice.New(seed)))
	}
	// endregion

	fmt.Print("ten levels:")
	for _, share := range dice.Ladder(10, 0.5, 200000, dice.New(seed)) {
		fmt.Printf(" %.3f", share)
	}
	fmt.Println()
}
