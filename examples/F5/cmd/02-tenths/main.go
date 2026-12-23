// Three tenths and a loop: numbers that are nearly the same.
//
//	go run ./F5/cmd/02-tenths
package main

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/near"
)

func main() {
	// region tenths
	a, b, c := 0.1, 0.2, 0.3
	fmt.Println(a+b == c)
	fmt.Println(a + b - c)
	// endregion
	fmt.Println(a+b, c)

	// region constants
	fmt.Println(0.1+0.2 == 0.3)
	// endregion

	// region loop
	sum := 0.0
	for i := 0; i < 10; i = i + 1 {
		sum = sum + 0.1
	}
	fmt.Println(sum, sum == 1)
	// endregion
	fmt.Println(sum + 0.1)

	// region near
	fmt.Println(near.Near(a+b, c, 1e-12), near.Near(sum, 1, 1e-12))
	// endregion

	fmt.Println("some numbers, the step to the next one, and that step as a share")
	for _, x := range []float64{1, 18.015, 1000, 1e9, 1e15, 1e16} {
		next := math.Nextafter(x, math.Inf(1))
		fmt.Println(x, next-x, (next-x)/x)
	}

	fmt.Println("the mass of Ca(OH)2 in two orders")
	front, back := 0.0, 0.0
	parts := []float64{40.078, 15.999, 15.999, 1.008, 1.008}
	for i := range parts {
		front, back = front+parts[i], back+parts[len(parts)-1-i]
	}
	fmt.Println(front, back, front == back, near.Near(front, back, 1e-12))

	fmt.Println("one large number and ten small ones, in two orders")
	big, small := 1e16, 1.0
	large, late := big, 0.0
	for i := 0; i < 10; i = i + 1 {
		large, late = large+small, late+small
	}
	late = late + big
	fmt.Printf("%.0f %.0f\n", large, late)

	fmt.Println("the difference of two masses that are nearly the same")
	full, empty := 25.4317, 25.4302
	fmt.Println(full-empty, (full-empty)/0.0015-1)
}
