// Package price counts what a calculation has to compute and to keep, before anybody starts it.
package price

import "math"

// region integrals

// Integrals is the number of different pushes (ab|cd) for so many functions.
func Integrals(functions int) int {
	pairs := functions * (functions + 1) / 2
	return pairs * (pairs + 1) / 2
}

// endregion

// region time

// Time is the time of a larger job from the measured time of a small one,
// if the time grows with a fixed power of the size.
func Time(small float64, times float64, power float64) float64 {
	return small * math.Pow(times, power)
}

// endregion

// Gigabytes is the memory for so many numbers of eight bytes.
func Gigabytes(numbers int) float64 { return 8 * float64(numbers) / 1e9 }
