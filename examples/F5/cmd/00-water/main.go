// The program that the reader types in the first hour: the molar mass of water in one line.
//
//	go run ./F5/cmd/00-water

// region whole
package main

import "fmt"

func main() {
	name := "H2O"
	mass := 2*1.008 + 15.999
	fmt.Println(name, mass, "g/mol")
}

// endregion
