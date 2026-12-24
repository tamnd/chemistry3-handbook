// Command 09-well finds the fifteen amounts in the water of the well.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/bottle"
)

func main() {
	if err := run(); err != nil {
		fmt.Println(err)
	}
}

func run() error {
	list := bottle.Well()
	// region recipe
	recipe := map[string]float64{ // mol/L
		"Ca+2":   2.0e-3,
		"HCO3-":  4.0e-3,
		"CO2":    0.2e-3,
		"NH4+":   0.2e-3,
		"HPO4-2": 0.1e-3,
	}
	// endregion
	totals, err := bottle.Totals(list, recipe)
	if err != nil {
		return err
	}
	r, err := bottle.Solve(list, totals)
	if err != nil {
		return err
	}
	fmt.Println("stone   put in, mmol/L")
	for _, stone := range r.Stones {
		fmt.Printf("%-7s %8.1f\n", stone, 1000*totals[stone])
	}
	fmt.Printf("\npH %.2f after %d steps\n", r.PH(), r.Steps())
	for _, s := range list {
		fmt.Printf("%-7s %10.3g mmol/L\n", s.Name, 1000*r.Amounts[s.Name])
	}
	bound := 1 - r.Amounts["Ca+2"]/totals["Ca+2"]
	fmt.Printf("\ncalcium with a partner: %.1f percent\n", 100*bound)
	fmt.Printf("ionic strength: %.2f mmol/L\n", 1000*bottle.Strength(list, r.Amounts))
	fmt.Printf("sum of the charges: %.4f mmol/L\n", 1000*clean(bottle.Charge(list, r.Amounts)))
	fmt.Println("\nstep  miss")
	for step, miss := range r.Misses {
		fmt.Printf("%4d  %.1e\n", step, miss)
	}
	return nil
}

// clean gives 0 for a sum that is only the last digits of its parts.
func clean(sum float64) float64 {
	if -1e-9 < sum && sum < 1e-9 {
		return 0
	}
	return sum
}
