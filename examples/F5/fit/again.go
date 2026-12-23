package fit

import (
	"fmt"
	"math"
)

// region dice
// Dice gives a die for the seed. Each call of the die gives a whole number from 0 to n-1.
// The same seed gives the same numbers again.
func Dice(seed int) func(n int) int {
	state := seed
	return func(n int) int {
		state = state * 16807 % 2147483647
		return state % n
	}
}

// endregion

// region draw
// Draw takes n times one of the numbers 0 to n-1 out of a bag, and puts it back each time.
func Draw(n int, die func(n int) int) []int {
	drawn := []int{}
	for range n {
		drawn = append(drawn, die(n))
	}
	return drawn
}

// endregion

// region scatter
// Scatter gives the mean of some numbers and their standard deviation.
func Scatter(numbers []float64) (float64, float64) {
	sum, squares := 0.0, 0.0
	for _, v := range numbers {
		sum = sum + v
	}
	mean := sum / float64(len(numbers))
	for _, v := range numbers {
		squares = squares + (v-mean)*(v-mean)
	}
	return mean, math.Sqrt(squares / float64(len(numbers)-1))
}

// endregion

// Line gives the start and the slope of the best straight line, and its r squared.
func Line(x, y []float64) (float64, float64, float64, error) {
	straight := func(p []float64, x float64) float64 { return p[0] + p[1]*x }
	best, err := Fit(straight, x, y, []float64{0, 0})
	if err != nil {
		return 0, 0, 0, fmt.Errorf("the straight line: %v", err)
	}
	return best.P[0], best.P[1], RSquare(y, best.Sum), nil
}

// region rsquare
// RSquare says which part of the scatter of y a model takes away. S is what the model leaves.
func RSquare(y []float64, s float64) float64 {
	_, scatter := Scatter(y)
	return 1 - s/(scatter*scatter*float64(len(y)-1))
}

// endregion
