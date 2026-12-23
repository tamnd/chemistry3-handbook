// The product 1·2·3 and so on in a whole number of 64 bits. The program gives no sign when it no longer fits.
//
//	go run ./F5/cmd/02-factorial
package main

import (
	"fmt"
	"math"
)

func main() {
	// region factorial
	product := 1
	for n := 1; n <= 22; n = n + 1 {
		product = product * n
		if n >= 19 {
			fmt.Println(n, product)
		}
	}
	// endregion
	fmt.Println(math.MaxInt64)
}
