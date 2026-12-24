package peaks

import "math"

// region noise
// Noise gives the standard uncertainty of an area when each reading has the
// standard uncertainty u, and the floor is known.
func Noise(x []float64, from, to, u float64) float64 {
	weight := map[int]float64{} // how much time each reading stands for
	for i := 1; i < len(x); i++ {
		middle := (x[i-1] + x[i]) / 2
		if middle < from || middle > to {
			continue
		}
		weight[i-1] = weight[i-1] + (x[i]-x[i-1])/2
		weight[i] = weight[i] + (x[i]-x[i-1])/2
	}
	squares := 0.0
	for _, w := range weight {
		squares = squares + w*w*u*u
	}
	return math.Sqrt(squares)
}

// endregion

// region worst
// Worst gives the largest error of the area of a bell, as a share, for readings with
// this step. The width of the bell is 1, and the first reading comes at 200 places.
func Worst(step float64) (float64, error) {
	largest := 0.0
	exact := math.Sqrt(2 * math.Pi)
	for k := range 200 {
		x := Times(-10*step+float64(k)*step/200, 10*step+step, step)
		area, err := Area(x, Sum(x, Bell(1, 0, 1)), x[0], x[len(x)-1], Level(0))
		if err != nil {
			return 0, err
		}
		largest = max(largest, math.Abs(area/exact-1))
	}
	return largest, nil
}

// endregion
