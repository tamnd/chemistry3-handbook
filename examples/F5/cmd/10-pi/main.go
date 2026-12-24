// The number pi from points thrown into a square, with the scatter of each answer.
//
//	go run ./F5/cmd/10-pi
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/dice"
)

func main() {
	const seed = 10
	fmt.Println("seed", seed)

	// region pi
	for points := 100; points <= 102400; points = points * 4 {
		share := dice.Inside(points, dice.New(seed))
		u := math.Sqrt(share * (1 - share) / float64(points))
		fmt.Printf("%6d points: %.3f, scatter %.3f\n", points, 4*share, 4*u)
	}
	// endregion
}
