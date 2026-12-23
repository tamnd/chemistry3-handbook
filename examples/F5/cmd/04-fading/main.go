// Command 04-fading draws the invented readings of a dye that fades in the light. Without a word it draws with the signs of a
// text. With the word picture it writes a picture for a browser.
package main

import (
	"fmt"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/plot"
)

// The readings are invented. They lie near the curve 0.2217 times exp(-0.01628 t), with t in seconds.
var (
	seconds  = []float64{5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60}
	readings = []float64{0.205, 0.187, 0.175, 0.159, 0.149, 0.135, 0.127, 0.114, 0.108, 0.099, 0.089, 0.084}
)

func main() {
	if len(os.Args) > 1 && os.Args[1] == "picture" {
		picture()
		return
	}
	text()
}

// region text
func text() {
	column := plot.Scale(0, 0.25, 0, 50)
	for i, t := range seconds {
		fmt.Printf("%2.0f s |", t)
		place := int(math.Round(column(readings[i])))
		for k := 0; k < place; k++ {
			fmt.Print(" ")
		}
		fmt.Println("*")
	}
}

// endregion

// region picture
func picture() {
	err := plot.Write(os.Stdout, plot.Plot{
		X: seconds, Y: readings,
		XWords: "time in the light, in s", YWords: "absorbance",
		Left: 0, Right: 60, Bottom: 0, Top: 0.25,
	})
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}

// endregion
