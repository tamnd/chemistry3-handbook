// Package peaks finds the area of a peak in a record: strips, floors, cuts and tails.
package peaks

import (
	"fmt"
	"math"
)

// region floor
// Floor gives the height of the floor at the time x.
type Floor func(x float64) float64

// Level is a floor with the same height at all times.
func Level(height float64) Floor {
	return func(x float64) float64 { return height }
}

// Line is a straight floor through two points.
func Line(x1, y1, x2, y2 float64) Floor {
	slope := (y2 - y1) / (x2 - x1)
	return func(x float64) float64 { return y1 + slope*(x-x1) }
}

// endregion

// region area
// Area adds the strips between the signal and the floor, from one limit to the other.
func Area(x, y []float64, from, to float64, floor Floor) (float64, error) {
	if err := check(x, y, from, to, floor); err != nil {
		return 0, err
	}
	sum := 0.0
	for i := 1; i < len(x); i++ {
		middle := (x[i-1] + x[i]) / 2
		if middle < from || middle > to {
			continue // this strip lies outside the limits
		}
		left := y[i-1] - floor(x[i-1])
		right := y[i] - floor(x[i])
		sum = sum + (x[i]-x[i-1])*(left+right)/2
	}
	return sum, nil
}

// endregion

// check looks at the record, the limits and the floor before anything is added.
func check(x, y []float64, from, to float64, floor Floor) error {
	if len(x) != len(y) {
		return fmt.Errorf("found %d times and %d signals, and each time needs one signal", len(x), len(y))
	}
	if len(x) < 2 {
		return fmt.Errorf("found %d readings, and one strip needs 2", len(x))
	}
	for i := range x {
		if bad(x[i]) || bad(y[i]) {
			return fmt.Errorf("reading %d: found time %v and signal %v, and numbers were expected",
				i+1, x[i], y[i])
		}
		if i > 0 && x[i] <= x[i-1] {
			return fmt.Errorf("reading %d: found time %v after %v, and the times must grow",
				i+1, x[i], x[i-1])
		}
	}
	if !(from < to) {
		return fmt.Errorf("found the limits %v and %v, and the first must be the smaller one", from, to)
	}
	first, last := x[0], x[len(x)-1]
	room := (last - first) / float64(len(x)-1) / 2 // half a step
	if from < first-room || to > last+room {
		return fmt.Errorf("found the limits %v and %v, and the record goes from %v to %v",
			from, to, first, last)
	}
	for i := range x {
		if x[i] >= from && x[i] <= to && bad(floor(x[i])) {
			return fmt.Errorf("reading %d: the floor has no height at the time %v", i+1, x[i])
		}
	}
	return nil
}

func bad(number float64) bool {
	return math.IsNaN(number) || math.IsInf(number, 0)
}
