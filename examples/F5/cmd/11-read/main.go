// From a line of SMILES to the table of neighbours, the formula and the number of rings.
//
//	go run ./F5/cmd/11-read
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/graph"
)

func main() {
	// region list
	lines := []string{"CCO", "COC", "CC(C)=O", "CC[OH2+]", "C1CC(C"}
	for _, line := range lines {
		m, err := graph.Read(line)
		if err != nil {
			fmt.Println(line, "cannot be read:", err)
			continue
		}
		fmt.Println(line, graph.Formula(m), "rings:", graph.Rings(m))
		show(m)
	}
	// endregion
}

// region show
// show prints the table of neighbours. On paper the first atom has the number 1.
func show(m graph.Molecule) {
	for i, near := range graph.Neighbours(m) {
		fmt.Print("  ", i+1, " ", m.Atoms[i].Name, ":")
		for _, j := range near {
			fmt.Print(" ", j+1)
		}
		fmt.Println()
	}
}

// endregion
