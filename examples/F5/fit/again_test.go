package fit

import (
	"math"
	"testing"
)

// The drawn numbers were computed with a program in Python.
func TestDraw(t *testing.T) {
	for _, c := range []struct {
		seed, n int
		want    []int
	}{
		{1921, 18, []int{7, 1, 0, 9, 1, 8, 6, 6, 15, 0, 2, 16, 12, 2, 15, 8, 8, 5}},
		{7, 5, []int{4, 3, 1, 0, 4}},
	} {
		for i, got := range Draw(c.n, Dice(c.seed)) {
			if got != c.want[i] {
				t.Errorf("seed %d, draw %d: got %d, want %d", c.seed, i+1, got, c.want[i])
			}
		}
	}
}

// Each number of the bag must come about equally often.
func TestTheDieIsFair(t *testing.T) {
	count := map[int]int{}
	die := Dice(1921)
	for range 18000 {
		count[die(18)]++
	}
	for i := range 18 {
		if count[i] < 850 || count[i] > 1150 {
			t.Errorf("number %d came %d times in 18000 draws; about 1000 were expected", i, count[i])
		}
	}
}

// Mean and standard deviation by hand: 2, 4, 6 has the mean 4 and the deviation 2.
func TestScatter(t *testing.T) {
	mean, deviation := Scatter([]float64{2, 4, 6})
	if mean != 4 || deviation != 2 {
		t.Errorf("got %v and %v, want 4 and 2", mean, deviation)
	}
}

// By hand: the points (0, 0), (1, 1), (2, 1) have the line 1/6 + x/2 and r squared 3/4.
func TestLine(t *testing.T) {
	start, slope, r2, err := Line([]float64{0, 1, 2}, []float64{0, 1, 1})
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range [][2]float64{{start, 1.0 / 6}, {slope, 0.5}, {r2, 0.75}} {
		if math.Abs(c[0]-c[1]) > 1e-9 {
			t.Errorf("got %v, want %v", c[0], c[1])
		}
	}
}
