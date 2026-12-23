// Command 04-scale asks where three numbers stand on the page, and goes back from a place to its number.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/plot"
)

func main() {
	// region use
	x := plot.Scale(0, 60, 60, 460)
	y := plot.Scale(0, 0.25, 320, 20)
	fmt.Println(x(24), y(0.15))
	// endregion
	// region back
	second := plot.Scale(60, 460, 0, 60)
	fmt.Println(second(220), second(x(24)))
	// endregion
}
