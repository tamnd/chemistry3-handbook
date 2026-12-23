// Command 09-lemon finds the pH of citric acid, 0.25 mol/L, with more and more sodium from baking soda.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/bottle"
)

func main() {
	list := bottle.Lemon()
	acid := 0.25 // mol/L
	fmt.Println("Na per acid   pH")
	for _, sodium := range []float64{0, 0.5, 1, 1.5, 2, 2.5, 3} {
		// Each Na+ came with HCO3-, which took one H+ and left as CO2 and water.
		totals := map[string]float64{"Cit-3": acid, "H+": 3*acid - sodium*acid}
		r, err := bottle.Solve(list, totals)
		if err != nil {
			fmt.Println(err)
			return
		}
		fmt.Printf("%11.1f %5.2f\n", sodium, r.PH())
	}
}
