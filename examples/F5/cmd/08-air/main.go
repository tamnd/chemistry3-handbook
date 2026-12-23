// Command 08-air follows the traces of clean air through one day of July with a list of 24 steps.
//
//	go run ./F5/cmd/08-air
//
// With the word all it prints every substance at noon.
package main

import (
	"fmt"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/network"
)

// all is the number of particles in one cubic centimetre of air at 298 K and 1 bar.
const all = 2.43e19

func main() {
	n, err := network.Open("../data/F5/clean-air-24/extract/steps.txt")
	if err != nil {
		stop(err)
	}
	start, err := n.Start(network.Air(all))
	if err != nil {
		stop(err)
	}
	rows, work, err := n.Day(start, 24, network.Tolerance{Share: 1e-4, Floor: 1e-6})
	if err != nil {
		stop(err)
	}
	if len(os.Args) > 1 && os.Args[1] == "all" {
		for i, name := range n.Names {
			fmt.Printf("%-7s %.2e\n", name, rows[12][i])
		}
		return
	}
	shown := []string{"O3", "NO", "NO2", "HO", "HO2", "HCHO"}
	fmt.Print("hour")
	for _, name := range shown {
		fmt.Printf(" %8s", name)
	}
	fmt.Println()
	for hour := 0; hour <= 24; hour += 3 {
		fmt.Printf("%4d", hour)
		for _, name := range shown {
			for i, other := range n.Names {
				if other == name {
					fmt.Printf(" %8.2e", rows[hour][i])
				}
			}
		}
		fmt.Println()
	}
	fmt.Println(work.Steps, "steps,", work.Refused, "refused")
}

func stop(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}
