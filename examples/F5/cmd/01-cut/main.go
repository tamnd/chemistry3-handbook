// The pieces of a formula, one on each line.
//
//	go run ./F5/cmd/01-cut
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
)

func main() {
	text := "C12H22O11"
	for i, piece := range formula.Cut(text) {
		fmt.Println(i+1, piece)
	}
}
