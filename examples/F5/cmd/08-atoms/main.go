// Command 08-atoms counts the atoms on both sides of each step of a list and names the steps that are not balanced.
//
//	go run ./F5/cmd/08-atoms F5/data/08-lost.txt
package main

import (
	"fmt"
	"os"

	"github.com/tamnd/chemistry3-handbook/examples/F5/network"
)

func main() {
	if len(os.Args) != 2 {
		stop(fmt.Errorf("wanted the name of a file with a list of steps"))
	}
	n, err := network.Open(os.Args[1])
	if err != nil {
		stop(err)
	}
	good := 0
	for j := range n.K {
		sum, err := n.Atoms(j)
		if err != nil {
			stop(err)
		}
		if len(sum) == 0 {
			good++
			continue
		}
		for _, element := range []string{"C", "H", "N", "O"} {
			if sum[element] != 0 {
				fmt.Printf("step %d: %+g %s\n", j+1, sum[element], element)
			}
		}
	}
	fmt.Println(good, "of", len(n.K), "steps are balanced")
}

func stop(err error) {
	fmt.Fprintln(os.Stderr, err)
	os.Exit(1)
}
