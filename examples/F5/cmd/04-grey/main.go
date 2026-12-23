// Command 04-grey prints the lightness of some colours, so that you can see which of them fall together in grey.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/plot"
)

func main() {
	// region table
	colours := []struct {
		Name             string
		Red, Green, Blue float64
	}{
		{"full red", 255, 0, 0},
		{"full green", 0, 255, 0},
		{"dark red", 192, 0, 0},
		{"dark green", 0, 128, 0},
		{"yellow", 255, 255, 0},
		{"paper", 255, 255, 255},
	}
	for _, c := range colours {
		fmt.Printf("%-10s %3.0f\n", c.Name, plot.Lightness(c.Red, c.Green, c.Blue))
	}
	// endregion
}
