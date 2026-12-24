// A thousand cells with 30 copies each, after one half-life.
//
//	go run ./F5/cmd/10-cells
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/dice"
)

func main() {
	const seed, cells, copies = 10, 1000, 30
	fmt.Println("seed", seed)

	// region thousand
	r := dice.New(seed)
	cellsWith := make([]int, copies+1)
	counts := []float64{}
	for i := 0; i < cells; i++ {
		left := dice.Steps(copies, 1, 0.5, r)[1]
		cellsWith[left]++
		counts = append(counts, float64(left))
	}
	mean, spread := dice.MeanSpread(counts)
	// endregion

	fmt.Print("the first 20 cells:")
	for _, left := range counts[:20] {
		fmt.Print(" ", left)
	}
	fmt.Println()
	fmt.Printf("mean %.2f, spread %.2f\n", mean, spread)
	for left, n := range cellsWith {
		if n > 0 {
			fmt.Println(left, "copies left in", n, "cells")
		}
	}
}
