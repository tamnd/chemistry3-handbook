// Command 09-two solves the water of the well with two tables that do not agree about CaHCO3+.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/bottle"
)

func main() {
	totals := map[string]float64{ // mol/L
		"H+": 4.7e-3, "Ca+2": 2.0e-3, "CO3-2": 4.2e-3, "PO4-3": 0.1e-3, "NH3": 0.2e-3,
	}
	fmt.Println("lg K    salt     pH     with a partner")
	for _, logK := range []float64{11.435, 6.27} {
		list := bottle.Change(bottle.Well(), "CaHCO3+", logK)
		without, err := bottle.Solve(list, totals)
		if err != nil {
			fmt.Println(err)
			return
		}
		with, err := bottle.SolveWithSalt(list, totals)
		if err != nil {
			fmt.Println(err)
			return
		}
		fmt.Printf("%6.3f  no     %.3f  %5.1f %%\n", logK, without.PH(), share(without, totals))
		fmt.Printf("%6.3f  yes    %.3f  %5.1f %%\n", logK, with.PH(), share(with, totals))
	}
}

// share gives the calcium with a partner, in percent.
func share(r bottle.Result, totals map[string]float64) float64 {
	return 100 * (1 - r.Amounts["Ca+2"]/totals["Ca+2"])
}
