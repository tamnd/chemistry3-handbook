package peaks

import "fmt"

// Top gives the time and the height of the highest reading above the floor.
func Top(x, y []float64, from, to float64, floor Floor) (float64, float64, error) {
	top, err := topReading(x, y, from, to, floor)
	if err != nil {
		return 0, 0, err
	}
	return x[top], y[top] - floor(x[top]), nil
}

func topReading(x, y []float64, from, to float64, floor Floor) (int, error) {
	if err := check(x, y, from, to, floor); err != nil {
		return 0, err
	}
	top := -1
	for i := range x {
		if x[i] < from || x[i] > to {
			continue
		}
		if top < 0 || y[i]-floor(x[i]) > y[top]-floor(x[top]) {
			top = i
		}
	}
	if top < 0 {
		return 0, fmt.Errorf("no reading lies between %v and %v", from, to)
	}
	if y[top] <= floor(x[top]) {
		return 0, fmt.Errorf("between %v and %v no reading lies above the floor", from, to)
	}
	return top, nil
}

// region halves
// Halves gives the front half and the back half of a peak at a share of its height.
// Asymmetry is the back half over the front half, at the share 0.1.
func Halves(x, y []float64, from, to, share float64, floor Floor) (float64, float64, error) {
	top, err := topReading(x, y, from, to, floor)
	if err != nil {
		return 0, 0, err
	}
	above := func(i int) float64 { return y[i] - floor(x[i]) }
	level := share * above(top)
	i := top
	for i > 0 && x[i] > from && above(i) > level {
		i-- // down the front
	}
	j := top
	for j < len(x)-1 && x[j] < to && above(j) > level {
		j++ // down the back
	}
	if above(i) > level || above(j) > level {
		return 0, 0, fmt.Errorf("the signal does not fall to %v of the height on both sides", share)
	}
	front := x[i] + (x[i+1]-x[i])*(level-above(i))/(above(i+1)-above(i))
	back := x[j] - (x[j]-x[j-1])*(level-above(j))/(above(j-1)-above(j))
	return x[top] - front, back - x[top], nil
}

// endregion
