// The functions of water and of ethane in seven sets.
//
//	go run ./Q2/cmd/03-sets
package main

import (
	"fmt"
	"log"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/sets"
)

func main() {
	for _, set := range []string{"STO-3G", "6-31G", "6-31G*", "cc-pVDZ", "def2-TZVP", "cc-pVTZ", "cc-pVQZ"} {
		water, err := sets.Molecule(set, 2, 1)
		if err != nil {
			log.Fatal(err)
		}
		ethane, err := sets.Molecule(set, 6, 2)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Printf("%-9s  water %3d  ethane %3d\n", set, water, ethane)
	}
}
