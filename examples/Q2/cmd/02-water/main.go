// One determinant for water in the set STO-3G: the energy after each round, and the seven levels.
//
//	go run ./Q2/cmd/02-water
package main

import (
	"fmt"
	"log"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/water"
)

func main() {
	molecule, err := water.Read("../data/Q2/water-ladder/extract")
	if err != nil {
		log.Fatal(err)
	}
	energies, last, err := molecule.Settle(1e-10, 100)
	if err != nil {
		log.Fatal(err)
	}
	end := energies[len(energies)-1]
	fmt.Println("round  energy in hartree  above the end in kJ/mol")
	for i, e := range energies {
		fmt.Printf("%5d %18.6f %24.5f\n", i, e, (e-end)*2625.4996)
	}
	levels, _ := water.Levels(last, molecule.Overlap)
	fmt.Printf("levels %.3f\n", levels)
}
