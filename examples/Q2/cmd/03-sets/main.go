// The functions of water and of ethanol in seven sets, and the end of the ladder of water by MP2.
//
//	go run ./Q2/cmd/03-sets
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/sets"
)

func main() {
	for _, set := range []string{"STO-3G", "6-31G", "6-31G*", "cc-pVDZ", "def2-TZVP", "cc-pVTZ", "cc-pVQZ"} {
		water, err := sets.Molecule(set, 2, 1)
		if err != nil {
			log.Fatal(err)
		}
		ethanol, err := sets.Molecule(set, 6, 3)
		if err != nil {
			log.Fatal(err)
		}
		fmt.Printf("%-9s  water %3d  ethanol %3d\n", set, water, ethanol)
	}
	file, err := os.Open("../data/Q2/set-trials/extract/rungs.csv")
	if err != nil {
		log.Fatal(err)
	}
	rows, err := csv.NewReader(file).ReadAll()
	file.Close()
	if err != nil {
		log.Fatal(err)
	}
	var part []float64
	for _, row := range rows[1:] {
		e, err := strconv.ParseFloat(row[4], 64)
		if err != nil {
			log.Fatal(err)
		}
		part = append(part, e)
	}
	for i := 0; i+1 < len(part); i++ {
		rung := float64(i + 2)
		fmt.Printf("rungs %d and %d: the end of the MP2 part at %.4f hartree\n", i+2, i+3, sets.Limit(rung, part[i], part[i+1]))
	}
}
