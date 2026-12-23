package network

import (
	"errors"
	"fmt"
	"math"
)

// region euler
// Euler takes one step of h seconds with the slope at its beginning.
func (n Network) Euler(c []float64, h float64) []float64 {
	next := make([]float64, len(c))
	for i, slope := range n.Slopes(c) {
		next[i] = c[i] + h*slope
	}
	return next
}

// endregion

// Heun takes one step of h seconds with the mean of the slopes at both ends.
func (n Network) Heun(c []float64, h float64) []float64 {
	first := n.Slopes(c)
	next := n.Euler(c, h)
	for i, second := range n.Slopes(next) {
		next[i] = c[i] + h*(first[i]+second)/2
	}
	return next
}

// errGuess comes when the better guesses do not settle down.
var errGuess = errors.New("the guesses for the end of the step do not settle; take a shorter step")

// region end
// End takes one step of h seconds with the slope at its end.
func (n Network) End(c []float64, h float64) ([]float64, error) {
	guess := append([]float64{}, c...) // begin with what is there now
	for range 20 {
		slopes := n.Slopes(guess)
		wrong := make([]float64, len(c))
		for i := range c {
			wrong[i] = c[i] + h*slopes[i] - guess[i]
		}
		better, err := solve(n.Bends(guess), h, wrong)
		if err != nil {
			return nil, err
		}
		settled := true
		for i := range guess {
			guess[i] = guess[i] + better[i]
			settled = settled && math.Abs(better[i]) <= 1e-10*math.Abs(guess[i])+tiny
		}
		if settled {
			return guess, nil
		}
	}
	return nil, errGuess
}

// endregion

// tiny is so small that no unit of this book has an amount like it.
const tiny = 1e-25

// solve finds x with (1 - h·bends) x = right: one equation for each substance.
// It takes one unknown after the other out of the equations below, the largest number first.
func solve(bends [][]float64, h float64, right []float64) ([]float64, error) {
	size := len(right)
	a := make([][]float64, size)
	for i := range a {
		a[i] = make([]float64, size)
		for m := range a[i] {
			a[i][m] = -h * bends[i][m]
		}
		a[i][i]++
	}
	x := append([]float64{}, right...)
	for m := range size {
		top := m
		for i := m + 1; i < size; i++ {
			if math.Abs(a[i][m]) > math.Abs(a[top][m]) {
				top = i
			}
		}
		if a[top][m] == 0 || math.IsNaN(a[top][m]) {
			return nil, errGuess
		}
		a[m], a[top], x[m], x[top] = a[top], a[m], x[top], x[m]
		for i := m + 1; i < size; i++ {
			f := a[i][m] / a[m][m]
			for q := m; q < size && f != 0; q++ {
				a[i][q] -= f * a[m][q]
			}
			x[i] -= f * x[m]
		}
	}
	for i := size - 1; i >= 0; i-- {
		for m := i + 1; m < size; m++ {
			x[i] -= a[i][m] * x[m]
		}
		x[i] /= a[i][i]
	}
	return x, nil
}

// Step takes one step with the method of that name: beginning (Euler), middle (Heun) or end.
func (n Network) Step(method string, c []float64, h float64) ([]float64, error) {
	switch method {
	case "beginning":
		return n.Euler(c, h), nil
	case "middle":
		return n.Heun(c, h), nil
	case "end":
		return n.End(c, h)
	}
	return nil, fmt.Errorf("found the method %q; wanted beginning, middle or end", method)
}
