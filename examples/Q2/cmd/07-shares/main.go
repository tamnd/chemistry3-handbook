// The shares of the shapes of alanine by a force field and by GFN2-xTB, in the warm and in the cold.
//
//	go run ./Q2/cmd/07-shares
package main

import (
	"encoding/csv"
	"fmt"
	"log"
	"os"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/shapes"
)

func main() {
	file, err := os.Open("../data/Q2/alanine-shapes/extract/cheap.csv")
	if err != nil {
		log.Fatal(err)
	}
	rows, err := csv.NewReader(file).ReadAll()
	file.Close()
	if err != nil {
		log.Fatal(err)
	}
	var force, quantum []shapes.Shape
	var names []string
	for _, row := range rows[1:] {
		if row[0] == "6" || row[0] == "11" {
			continue // by GFN2-xTB these two slide into 4 and 10
		}
		e, err := strconv.ParseFloat(row[1], 64)
		if err != nil {
			log.Fatal(err)
		}
		g, err := strconv.ParseFloat(row[3], 64)
		if err != nil {
			log.Fatal(err)
		}
		names = append(names, row[0])
		force = append(force, shapes.Shape{Energy: e, Copies: 1})
		quantum = append(quantum, shapes.Shape{Energy: 2625.4996 * g, Copies: 1})
	}
	fmt.Println("shape   MMFF94: 298 K   20 K   GFN2-xTB: 298 K   20 K")
	a, b := shapes.Shares(force, 298.15), shapes.Shares(force, 20)
	c, d := shapes.Shares(quantum, 298.15), shapes.Shares(quantum, 20)
	for i, name := range names {
		fmt.Printf("%5s %14.1f%% %5.1f%% %16.1f%% %5.1f%%\n", name, 100*a[i], 100*b[i], 100*c[i], 100*d[i])
	}
}
