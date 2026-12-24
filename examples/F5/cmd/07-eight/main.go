// Eight readings, the transform, and the way back.
package main

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/transform"
)

// region main
func main() {
	y := []complex128{1.5, 0.354, 0, -0.354, -1.5, -0.354, 0, 0.354}
	numbers := transform.Forward(y)
	readings := transform.Back(numbers)
	for j := range numbers {
		fmt.Printf("%d %6.2f %7.3f\n", j, real(numbers[j]), real(readings[j]))
	}
}

// endregion
