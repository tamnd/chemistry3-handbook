// Three walks downhill on the test surface: the first three steps for a pencil, then the length of each walk.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/surface"
	"github.com/tamnd/chemistry3-handbook/examples/Q2/walk"
)

func main() {
	fmt.Println("Fixed factor 0.0002 from (-1.00, 0.80)")
	fmt.Println("step       x       y   height  slope x  slope y")
	path, _ := walk.Fixed(surface.Place{X: -1, Y: 0.8}, 0.0002, 1000)
	for i, p := range path[:4] {
		height, slope := surface.At(p)
		fmt.Printf("%4d %7.4f %7.4f %8.2f %8.1f %8.1f\n", i, p.X, p.Y, height, slope.X, slope.Y)
	}

	fmt.Println("\nSteps to the end, and the valley")
	fmt.Println("start         fixed        search       learned")
	for _, p := range []surface.Place{{X: -1, Y: 0.8}, {X: -0.75, Y: 0.55}, {X: 0, Y: 1.5}, {X: 0.5, Y: 0.5}, {X: 1, Y: 1}} {
		fmt.Printf("(%5.2f, %.2f)", p.X, p.Y)
		a, _ := walk.Fixed(p, 0.0002, 1000)
		b, _ := walk.Search(p, 1000)
		c, _ := walk.Learned(p, 1000)
		for _, w := range [][]surface.Place{a, b, c} {
			fmt.Printf("  %-6s %4d", walk.Valley(w[len(w)-1]), len(w)-1)
		}
		fmt.Println()
	}

	fmt.Println("\nFixed factor from (-0.75, 0.80), at most 1000 steps")
	for _, factor := range []float64{0.0001, 0.0002, 0.0003, 0.0004, 0.00045, 0.0005, 0.0006, 0.0008} {
		path, settled := walk.Fixed(surface.Place{X: -0.75, Y: 0.8}, factor, 1000)
		if settled {
			fmt.Printf("%.5f  %3d steps\n", factor, len(path)-1)
		} else {
			fmt.Printf("%.5f  not settled\n", factor)
		}
	}
}
