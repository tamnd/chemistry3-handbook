// The number of integrals for water in five sets, and the time of a molecule twice as large.
//
//	go run ./Q2/cmd/02-price
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/Q2/price"
)

func main() {
	for _, functions := range []int{7, 13, 24, 58, 115} {
		n := price.Integrals(functions)
		fmt.Printf("%4d functions %9d integrals %8.5f GB\n", functions, n, price.Gigabytes(n))
	}
	for _, power := range []float64{3, 4, 5, 7} {
		fmt.Printf("power %.0f: twice the size costs %3.0f times the time\n", power, price.Time(1, 2, power))
	}
}
