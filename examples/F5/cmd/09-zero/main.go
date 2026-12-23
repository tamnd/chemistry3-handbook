// Command 09-zero takes the first step for the water of the well in two ways.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/bottle"
)

func main() {
	list := bottle.Well()
	totals := map[string]float64{ // mol/L
		"H+": 4.7e-3, "Ca+2": 2.0e-3, "CO3-2": 4.2e-3, "PO4-3": 0.1e-3, "NH3": 0.2e-3,
	}
	plain, logs, err := bottle.FirstStep(list, totals)
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Println("one step from 1e-07 mol/L")
	fmt.Println("stone   plain amounts  logarithms")
	for j, stone := range []string{"H+", "Ca+2", "CO3-2", "PO4-3", "NH3"} {
		fmt.Printf("%-7s %13.2e %11.2e\n", stone, plain[j], logs[j])
	}
}
