// The short programs of the figures, the questions and the problems of Chapter 1, so that the outputs in the book come from a run.
//
//	go run ./F5/cmd/01-check
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
)

func main() {
	fmt.Println("four short programs of the first check")
	n := 2
	n = n + 1
	fmt.Println(n)
	fmt.Println("2+2")
	fmt.Println("2" + "2")
	oxygen := 15.999
	fmt.Println("before:", oxygen)
	oxygen = 16
	fmt.Println(2 * oxygen)

	fmt.Println("carbon dioxide")
	name := "CO2"
	carbon := 12.011
	oxygen = 15.999
	mass := carbon + 2*oxygen
	fmt.Println(name, mass, "g/mol")

	fmt.Println("the numbers of the first program as whole numbers")
	fmt.Println(7/2, 7.0/2)

	fmt.Println("the problem with a loop")
	capitals()

	fmt.Println("characters and bytes")
	for _, text := range []string{"H2O", "CuSO4·5H2O", "CuSO4*5H2O", "Na2SO4·10H2O", "MgSO4·7H2O", "5 °C", "µg", "CuSO₄·5H₂O", "KAl(SO4)2·12H2O", "Fe2O3", "25 °C", "H₂O", "Na2CO3·10H2O", "CO2"} {
		fmt.Println(text, len([]rune(text)), len(text))
	}

	fmt.Println("the bytes of a formula, each one taken for a character")
	text := "CuSO4·5H2O"
	for i := 0; i < len(text); i++ {
		fmt.Print(string(rune(text[i])))
	}
	fmt.Println()

	fmt.Println("formulas of the questions, the problems and the lab")
	for _, text := range []string{
		"CO", "Co", "Ca(OH)2", "Mg(OH)2", "Al(OH)3", "He(LiNe)2", "MgCL2", "MgCl2",
		"K2CO3", "(NH4)2SO4", "Ca3(PO4)2", "CaCO3", "NaHCO3", "NaHC03", "KAl(SO4)2·12H2O",
		"CuSO4", "CuSO4·H2O", "Na2SO4·10H2O", "MgSO4·7H2O", "((CH3)3Si)2O", "C12H22O11",
		"[Co(NH3)6]Cl3", "Co(NH3)6Cl3", "Ca(OH2", "CaOH)2", "Oh", "Fe(OH)3", "FeCl2.4H2O", "CH3COOH", "Water",
		"CaOH2", "H2O2", "NO", "(H9999)999", "H999999999", "Fe0.94O", "Mg(HCO3)2", "Na2CO3·10H2O", "(NH4)2CO3", "CH4",
		"Ca()2", "·H2O", "2H2O", "Ca(OH·H2O)", "MgSO4", "Na2SO4", "nacl",
	} {
		atoms, err := formula.Parse(text)
		if err != nil {
			fmt.Println(text, "cannot be read:", err)
			continue
		}
		mass, err := formula.Mass(atoms)
		fmt.Printf("%s %.3f %v %v\n", text, mass, atoms, err)
	}
}

func capitals() {
	// region capitals
	text := "C6H12O6"
	n := 0
	for _, r := range text {
		if r >= 'A' && r <= 'Z' {
			n = n + 1
		}
	}
	fmt.Println(n)
	// endregion
}
