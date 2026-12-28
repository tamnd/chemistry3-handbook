// A walk uphill on the test surface, and the way down from its end on both sides.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/pass"
	"github.com/tamnd/chemistry3-handbook/examples/Q2/surface"
	"github.com/tamnd/chemistry3-handbook/examples/Q2/walk"
)

func main() {
	for _, start := range []surface.Place{{X: -0.7, Y: 1.2}, {X: 0.5, Y: 0}, {X: -0.5, Y: 1.5}} {
		fmt.Printf("start (%.2f, %.2f)\n", start.X, start.Y)
		path, settled := pass.Climb(start, 0.1, 200)
		if !settled {
			fmt.Println("  no pass in 200 steps")
			continue
		}
		top := path[len(path)-1]
		height, _ := surface.At(top)
		low, high := surface.Main(top)
		fmt.Printf("  %d steps to (%.4f, %.4f), height %.2f\n", len(path)-1, top.X, top.Y, height)
		fmt.Printf("  curvatures %.1f and %.1f\n", low, high)
		for _, side := range []float64{1, -1} {
			way := pass.Down(top, side, 0.01)
			end := way[len(way)-1]
			fmt.Printf("  down to the %s valley, %.2f long\n", walk.Valley(end), 0.01*float64(len(way)-1))
		}
	}
}
