// This program fits the temperatures of a cup that cools, with three models.
package main

import (
	"fmt"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
	"github.com/tamnd/chemistry3-handbook/examples/F5/table"
)

// room is the temperature of the room in °C. Write your own number here.
const room = 21.0

func main() {
	name := "F5/data/05-cup.csv"
	if len(os.Args) > 1 {
		name = os.Args[1] // your own file
	}
	file, err := os.Open(name)
	if err != nil {
		fmt.Println(err)
		return
	}
	defer file.Close()
	cup, err := table.Read(file)
	if err != nil {
		fmt.Println(name, err)
		return
	}
	t, err := cup.Column("t_min")
	if err != nil {
		fmt.Println(err)
		return
	}
	temp, err := cup.Column("temp_C")
	if err != nil {
		fmt.Println(err)
		return
	}
	// region models
	known := func(p []float64, t float64) float64 {
		return room + p[0]*math.Exp(-p[1]*t)
	}
	free := func(p []float64, t float64) float64 {
		return p[2] + p[0]*math.Exp(-p[1]*t)
	}
	second := func(p []float64, t float64) float64 {
		return room + p[0]*math.Exp(-p[1]*t) + p[2]*math.Exp(-p[3]*t)
	}
	// endregion
	show("room known", known, t, temp, []float64{20, 0.02})
	show("room free", free, t, temp, []float64{20, 0.02, room})
	show("second loss", second, t, temp, []float64{20, 0.02, 2, 0.5})
}

// show fits one model and prints its numbers and the typical miss.
func show(name string, f fit.Model, t, temp, start []float64) {
	best, err := fit.Fit(f, t, temp, start)
	if err != nil {
		fmt.Println(name, err)
		return
	}
	fmt.Printf("%-12s", name)
	for j := range best.P {
		fmt.Printf(" %.3g ± %.1g ", best.P[j], best.U[j])
	}
	fmt.Printf(" typical miss %.2f\n", math.Sqrt(best.Sum/float64(len(t))))
}
