// The short programs of the questions and the problems of Chapter 11, so that the outputs in the book come from a run.
//
//	go run ./F5/cmd/11-check
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/graph"
)

func main() {
	for _, line := range []string{
		"CC(C)C1CCC(C)CC1O", "CC(=O)Nc1ccc(O)cc1", "C1CC1C", "C1CC(C)CC1",
	} {
		m, err := graph.Read(line)
		if err != nil {
			fmt.Println(line, "cannot be read:", err)
			continue
		}
		fmt.Println(line, graph.Formula(m), "rings:", graph.Rings(m), graph.InRing(m))
	}
}
