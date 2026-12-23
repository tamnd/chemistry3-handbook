// Command 04-ticks prints the ticks for two ranges, and the tick that gets lost without the small number.
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/plot"
)

func main() {
	// region ranges
	fmt.Printf("%.2f\n", plot.Ticks(0.0835, 0.2217, 8))
	fmt.Printf("%.0f\n", plot.Ticks(273, 314, 6))
	// endregion
	// region lost
	hi, step := 0.3, 0.1
	fmt.Println(hi/step, math.Floor(hi/step), math.Floor(hi/step+1e-9))
	// endregion
}
