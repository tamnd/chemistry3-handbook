// The nine tests of Chapter 2 against the eight mistakes: what each copy says, and each set of tests that catches all.
//
//	go run ./F5/cmd/02-matrix
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt"
)

var good = []hunt.Case{
	{Text: "H2O", Want: map[string]int{"H": 2, "O": 1}},
	{Text: "NaCl", Want: map[string]int{"Na": 1, "Cl": 1}},
	{Text: "C12H22O11", Want: map[string]int{"C": 12, "H": 22, "O": 11}},
	{Text: "Ca(OH)2", Want: map[string]int{"Ca": 1, "O": 2, "H": 2}},
	{Text: "CH3COOH", Want: map[string]int{"C": 2, "H": 4, "O": 2}},
	{Text: "CuSO4·5H2O", Want: map[string]int{"Cu": 1, "S": 1, "O": 9, "H": 10}},
	{Text: "Al2(SO4)3", Want: map[string]int{"Al": 2, "S": 3, "O": 12}},
	{Text: "Ca(CH3COO)2·10H2O", Want: map[string]int{"Ca": 1, "C": 4, "H": 26, "O": 14}},
	{Text: "C8H9NO2", Want: map[string]int{"C": 8, "H": 9, "N": 1, "O": 2}},
}

func main() {
	copies := hunt.Copies[1:9]
	caught := []int{} // for each test the copies that it catches, one bit for each copy
	names := []string{}
	for _, c := range good {
		bits := 0
		for i, copy := range copies {
			if line := copy.Good(c); line != "" {
				bits |= 1 << i
				fmt.Println(copy.Name, line)
			}
		}
		caught, names = append(caught, bits), append(names, c.Text)
	}
	for _, text := range []string{"Water", "Ca(OH2"} {
		bits := 0
		for i, copy := range copies {
			if line := copy.Bad(text); line != "" {
				bits |= 1 << i
				fmt.Println(copy.Name, line)
			}
		}
		caught, names = append(caught, bits), append(names, text)
	}
	for i, name := range names {
		fmt.Printf("%-20s %08b (h to a)\n", name, caught[i])
	}
	fmt.Println("smallest sets of the nine tests of the table")
	smallest(names[:7], caught[:7], names[9:], caught[9:])
	fmt.Println("smallest sets with the long formula")
	smallest(append(names[:7:7], names[7]), append(caught[:7:7], caught[7]), names[9:], caught[9:])
}

func smallest(names []string, caught []int, badNames []string, bad []int) {
	names, caught = append(names[:len(names):len(names)], badNames...), append(caught[:len(caught):len(caught)], bad...)
	for size := 1; size <= len(names); size++ {
		found := 0
		for set := 0; set < 1<<len(names); set++ {
			n, all := 0, 0
			for i := range names {
				if set&(1<<i) != 0 {
					n, all = n+1, all|caught[i]
				}
			}
			if n != size || all != 0xff {
				continue
			}
			found++
			for i, name := range names {
				if set&(1<<i) != 0 {
					fmt.Print(name, "  ")
				}
			}
			fmt.Println()
		}
		if found > 0 {
			fmt.Println(found, "sets of", size)
			return
		}
	}
}
