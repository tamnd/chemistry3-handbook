// The number of pairs of atoms in a molecule with n atoms, on two ways. The first way turns over above 20.
//
//	go run ./F5/cmd/02-pairs
package main

import "fmt"

func product(n int) int {
	result := 1
	for i := 1; i <= n; i = i + 1 {
		result = result * i
	}
	return result
}

func main() {
	fmt.Println("atoms  first way  second way")
	for _, n := range []int{3, 5, 9, 14, 20, 21, 22, 26} {
		first := product(n) / (2 * product(n-2))
		fmt.Printf("%5d  %9d  %10d\n", n, first, n*(n-1)/2)
	}
}
