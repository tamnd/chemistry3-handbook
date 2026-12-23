// The tests of examples/F5/hunt/hunt.go against all copies of the parser: which lamps are red?
//
//	go run ./F5/cmd/02-hunt
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/hunt"
)

func main() {
	for _, copy := range hunt.Copies {
		var red []string
		for _, c := range hunt.Good {
			if line := copy.Good(c); line != "" {
				red = append(red, line)
			}
		}
		for _, text := range hunt.Bad {
			if line := copy.Bad(text); line != "" {
				red = append(red, line)
			}
		}
		lamp := "green"
		if len(red) > 0 {
			lamp = "RED"
		}
		fmt.Println(copy.Name, lamp)
		for _, line := range red {
			fmt.Println("   ", line)
		}
	}
}
