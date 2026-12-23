// The first program of the book: the molar mass of water.
//
//	go run ./F5/cmd/01-water

// region whole
package main

import "fmt"

func main() {
	name := "H2O"
	hydrogen := 1.008
	oxygen := 15.999
	mass := 2*hydrogen + oxygen
	fmt.Println(name, mass, "g/mol")
}

// endregion
