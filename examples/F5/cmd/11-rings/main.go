// Atoms, bonds and rings of nine molecules.
//
//	go run ./F5/cmd/11-rings
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/graph"
)

func main() {
	for _, s := range [][2]string{
		{"ethanol", "CCO"},
		{"benzene", "c1ccccc1"},
		{"menthol", "CC1CCC(C(C)C)C(O)C1"},
		{"vitamin C", "C(C(C1C(=C(C(=O)O1)O)O)O)O"},
		{"naphthalene", "c1ccc2ccccc2c1"},
		{"caffeine", "Cn1cnc2c1c(=O)n(C)c(=O)n2C"},
		{"sucrose", "OCC1OC(CO)(OC2OC(CO)C(O)C(O)C2O)C(O)C1O"},
		{"adamantane", "C1C2CC3CC1CC(C2)C3"},
		{"cholesterol", "CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C"},
	} {
		m, err := graph.Read(s[1])
		if err != nil {
			fmt.Println(s[0], "cannot be read:", err)
			continue
		}
		in := 0
		for _, yes := range graph.InRing(m) {
			if yes {
				in++
			}
		}
		fmt.Printf("%-12s %-10s %2d atoms %2d bonds %d rings %2d bonds in rings\n",
			s[0], graph.Formula(m), len(m.Atoms), len(m.Bonds), graph.Rings(m), in)
	}
}
