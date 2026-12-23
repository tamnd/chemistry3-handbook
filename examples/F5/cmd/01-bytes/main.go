// The characters and the bytes of a formula with a dot.
//
//	go run ./F5/cmd/01-bytes
package main

import "fmt"

func main() {
	// region bytes
	text := "CuSO4·5H2O"
	fmt.Println(len([]rune(text)), "characters")
	fmt.Println(len(text), "bytes")
	fmt.Println([]byte(text))
	// endregion
}
