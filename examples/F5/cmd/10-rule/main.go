// The numbers of two remainder rules, until one comes back.
//
//	go run ./F5/cmd/10-rule
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/dice"
)

func main() {
	round(7, 5, 3, 16)
	round(7, 4, 3, 16)
}

// region round
func round(start, a, c, m int) {
	seen := map[int]bool{}
	number := start
	for !seen[number] {
		fmt.Print(number, " ")
		seen[number] = true
		number = dice.Next(number, a, c, m)
	}
	fmt.Println("and then", number, "again")
}

// endregion
