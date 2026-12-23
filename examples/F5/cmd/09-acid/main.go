// Command 09-acid finds the pH of acetic acid, 0.10 mol/L.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/bottle"
)

func main() {
	list := bottle.Acid()
	totals, err := bottle.Totals(list, map[string]float64{"HAc": 0.10})
	if err != nil {
		fmt.Println(err)
		return
	}
	r, err := bottle.Solve(list, totals)
	if err != nil {
		fmt.Println(err)
		return
	}
	fmt.Printf("pH %.2f after %d steps\n", r.PH(), r.Steps())
	for _, s := range list {
		fmt.Printf("%-4s %9.3g mol/L\n", s.Name, r.Amounts[s.Name])
	}
}
