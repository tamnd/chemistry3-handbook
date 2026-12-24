// Where a fast wave comes to rest when it is read 100 times in a second.
package main

import "fmt"

// region main
func main() {
	rate := 100.0
	for _, turns := range []float64{60, 90, 130, 250} {
		for turns > rate/2 {
			turns = turns - rate
		}
		fmt.Println(turns)
	}
}

// endregion
