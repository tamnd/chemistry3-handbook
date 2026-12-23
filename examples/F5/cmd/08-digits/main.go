// Command 08-digits follows the slow step A -> B to 40 seconds with more and more steps, once with about 7 digits in each number
// and once with about 16.
//
//	go run ./F5/cmd/08-digits
package main

import (
	"fmt"
	"math"
)

func main() {
	right := math.Exp(-0.04 * 40)
	fmt.Printf("right: %.10f\n     steps   7 digits  16 digits\n", right)
	for steps := 10; steps <= 1e8; steps = steps * 10 {
		fmt.Printf("%10d %10.1e %10.1e\n", steps, float64(short(steps))-right, long(steps)-right)
	}
}

// region short
// short takes the steps with float32, which keeps about 7 digits.
func short(steps int) float32 {
	a, h := float32(1), 40/float32(steps)
	for k := 0; k < steps; k++ {
		a = a - h*0.04*a
	}
	return a
}

// endregion

// long does the same with float64, which keeps about 16.
func long(steps int) float64 {
	a, h := 1.0, 40/float64(steps)
	for k := 0; k < steps; k++ {
		a = a - h*0.04*a
	}
	return a
}
