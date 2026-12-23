// Command 08-weigh makes one constant after the other larger by a tenth, runs the day again up to noon,
// and prints by how many percent three traces change.
//
//	go run ./F5/cmd/08-weigh
package main

import (
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/network"
)

const path = "../data/F5/clean-air-24/extract/steps.txt"

func main() {
	n, err := network.Open(path)
	if err != nil {
		stop(err)
	}
	text, _ := os.ReadFile(path)
	var names []string // the steps as they stand in the file
	for _, line := range strings.Split(string(text), "\n") {
		step, _, ok := strings.Cut(line, " ; ")
		if ok && line[0] != '#' {
			names = append(names, step)
		}
	}
	places := make([]int, 3)
	for i, name := range n.Names {
		for p, wanted := range []string{"O3", "HO", "HCHO"} {
			if name == wanted {
				places[p] = i
			}
		}
	}
	plain := noon(n)
	fmt.Printf("%-26s %6s %6s %6s\n", "10 percent more of", "O3", "HO", "HCHO")
	// region weigh
	for j := range n.K {
		c := noon(n.Faster(j, 1.1))
		fmt.Printf("%-26s", names[j])
		for _, i := range places {
			fmt.Printf(" %+6.2f", 100*(c[i]/plain[i]-1))
		}
		fmt.Println()
	}
	// endregion
}

func noon(n network.Network) []float64 {
	start, err := n.Start(network.Air(2.43e19))
	if err != nil {
		stop(err)
	}
	rows, _, err := n.Day(start, 12, network.Tolerance{Share: 1e-4, Floor: 1e-6})
	if err != nil {
		stop(err)
	}
	return rows[12]
}

func stop(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}
