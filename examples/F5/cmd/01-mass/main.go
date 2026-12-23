// From the text of a formula to its atoms and its molar mass.
//
//	go run ./F5/cmd/01-mass
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
)

func main() {
	// region list
	texts := []string{"H2O", "Ca(OH)2", "CuSO4·5H2O", "NaCL"}
	for _, text := range texts {
		atoms, err := formula.Parse(text)
		if err != nil {
			fmt.Println(text, "cannot be read:", err)
			continue
		}
		mass, err := formula.Mass(atoms)
		if err != nil {
			fmt.Println(text, "cannot be weighed:", err)
			continue
		}
		fmt.Printf("%s %.3f g/mol %v\n", text, mass, atoms)
	}
	// endregion
}
