package peaks

import (
	"fmt"
	"math"
)

// region valley
// Valley gives the time of the lowest reading between two tops.
// The times of the two tops go in.
func Valley(x, y []float64, first, second float64) (float64, error) {
	low := -1 // the number of the lowest reading; -1 says that there is none yet
	begin, end := -1, -1
	for i := range x {
		if x[i] < first || x[i] > second {
			continue
		}
		if begin < 0 {
			begin = i
		}
		end = i
		if low < 0 || y[i] < y[low] {
			low = i
		}
	}
	if low < 0 || low == begin || low == end {
		return 0, fmt.Errorf("no valley between %v and %v: the lowest reading is not inside",
			first, second)
	}
	return x[low], nil
}

// endregion

// region two
// TwoHeights finds how often the shapes a and b must be taken so that their sum
// comes as close as possible to the signal y.
func TwoHeights(y, a, b []float64) (float64, float64, error) {
	aa, ab, bb, ay, by := 0.0, 0.0, 0.0, 0.0, 0.0
	for i := range y {
		aa = aa + a[i]*a[i]
		ab = ab + a[i]*b[i]
		bb = bb + b[i]*b[i]
		ay = ay + a[i]*y[i]
		by = by + b[i]*y[i]
	}
	apart := aa*bb - ab*ab
	if apart < 1e-9*aa*bb {
		return 0, 0, fmt.Errorf("the two shapes are the same, and no signal can tell them apart")
	}
	return (ay*bb - by*ab) / apart, (by*aa - ay*ab) / apart, nil
}

// endregion

// Bell is a peak of Gauss with its height, the time of its top and its width sigma.
func Bell(height, top, width float64) func(x float64) float64 {
	return func(x float64) float64 {
		z := (x - top) / width
		return height * math.Exp(-z*z/2)
	}
}

// Tailed is a bell with a tail: each part of a bell of this area, place and width sigma
// comes out later, and the late part falls off as an exponential with the time tail.
// With the tail 0 it is a bell.
func Tailed(area, place, width, tail float64) func(x float64) float64 {
	if tail == 0 {
		return Bell(area/(width*math.Sqrt(2*math.Pi)), place, width)
	}
	return func(x float64) float64 {
		late := x - place
		return area / (2 * tail) * math.Exp(width*width/(2*tail*tail)-late/tail) *
			math.Erfc((width/tail-late/width)/math.Sqrt2)
	}
}

// Sum lays shapes on each other and reads them at the times x.
func Sum(x []float64, shapes ...func(x float64) float64) []float64 {
	y := []float64{}
	for _, t := range x {
		total := 0.0
		for _, shape := range shapes {
			total = total + shape(t)
		}
		y = append(y, total)
	}
	return y
}

// Times gives the times from the first to the last with an even step.
func Times(first, last, step float64) []float64 {
	n := int(math.Round((last - first) / step))
	x := []float64{}
	for i := 0; i <= n; i++ {
		x = append(x, first+float64(i)*step)
	}
	return x
}
