// Rounds of numbers: each atom takes the sum of the numbers of its neighbours.
//
//	go run ./F5/cmd/11-numbers
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/graph"
)

func main() {
	fmt.Println("first the round, then the numbers of the atoms in the order of the line")
	rounds("ethanol", "CCO", 2)
	rounds("dimethyl ether", "COC", 2)
	rounds("2-methylbutane", "CC(C)CC", 3)
	rounds("cholesterol", "CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C", 3)

	fmt.Println("do these two differ after ten rounds?")
	for _, pair := range [][2]string{
		{"CCO", "COC"},
		{"CCO", "OCC"},
		{"C1CCC2CCCCC2C1", "C1CCCC1C1CCCC1"},
	} {
		a, err := graph.Read(pair[0])
		if err != nil {
			fmt.Println(pair[0], "cannot be read:", err)
			continue
		}
		b, err := graph.Read(pair[1])
		if err != nil {
			fmt.Println(pair[1], "cannot be read:", err)
			continue
		}
		fmt.Println(pair[0], pair[1], graph.Differ(a, b, 10))
	}
}

func rounds(name, line string, n int) {
	m, err := graph.Read(line)
	if err != nil {
		fmt.Println(name, "cannot be read:", err)
		return
	}
	fmt.Println(name, line)
	numbers := graph.First(m)
	for i := 0; i <= n; i++ {
		fmt.Println(i, numbers)
		numbers = graph.Round(m, numbers)
	}
}
