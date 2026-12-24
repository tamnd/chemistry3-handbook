package dice

import (
	"math"
	"testing"
)

// The round of sixteen was made with a pencil, and the first numbers of the dice with a second program, in Python.
func TestNext(t *testing.T) {
	want := []int{7, 6, 1, 8, 11, 10, 5, 12, 15, 14, 9, 0, 3, 2, 13, 4, 7}
	for i := 1; i < len(want); i++ {
		if got := Next(want[i-1], 5, 3, 16); got != want[i] {
			t.Errorf("after %d comes %d, want %d", want[i-1], got, want[i])
		}
	}
	if got := Next(15, 4, 3, 16); got != 15 {
		t.Errorf("with a = 4 the number after 15 is %d, want 15", got)
	}
}

func TestSeed(t *testing.T) {
	r, again := New(10), New(10)
	for _, want := range []float64{0.7850, 0.0593, 0.1476, 0.8311, 0.4192, 0.4682} {
		got := r.Float64()
		if math.Abs(got-want) > 0.00005 {
			t.Errorf("found %.4f, want %.4f", got, want)
		}
		if other := again.Float64(); other != got {
			t.Errorf("the same seed gave %g and %g", got, other)
		}
	}
}

// The mean of many cells must lie on n exp(-kt) within four times its own scatter, and both programs must agree with it.
func TestMeanIsTheCurve(t *testing.T) {
	const cells, copies = 4000, 30
	r := New(1)
	for _, c := range []struct{ k, time float64 }{{1, 0.1}, {1, 0.6931}, {0.2, 5}, {3, 1}} {
		q := math.Exp(-c.k * c.time)
		want, limit := copies*q, 4*math.Sqrt(copies*q*(1-q)/cells)
		steps, jumps := 0.0, 0.0
		for i := 0; i < cells; i++ {
			steps += float64(Steps(copies, 5, 1-math.Exp(-c.k*c.time/5), r)[5])
			for _, when := range Decay(copies, c.k, r) {
				if when > c.time {
					jumps++
				}
			}
		}
		if math.Abs(steps/cells-want) > limit || math.Abs(jumps/cells-want) > limit {
			t.Errorf("k %g, time %g: steps %.3f, jumps %.3f, want %.3f within %.3f", c.k, c.time, steps/cells, jumps/cells, want, limit)
		}
	}
}

// The mean time of the last copy is 1 + 1/2 + ... + 1/30 = 3.99499 in the unit 1/k, and its spread is 1.26970.
func TestLastCopy(t *testing.T) {
	last := []float64{}
	r := New(2)
	for i := 0; i < 4000; i++ {
		times := Decay(30, 1, r)
		for j := 1; j < len(times); j++ {
			if times[j] < times[j-1] {
				t.Fatalf("copy %d goes before copy %d", j+1, j)
			}
		}
		last = append(last, times[29])
	}
	mean, spread := MeanSpread(last)
	if math.Abs(mean-3.99499) > 4*1.26970/math.Sqrt(4000) || math.Abs(spread-1.26970) > 0.08 {
		t.Errorf("the last copy goes after %.3f, spread %.3f", mean, spread)
	}
}

func TestLevels(t *testing.T) {
	for _, c := range []struct{ gap, want float64 }{{0, 0.5}, {0.5, 0.37754}, {1, 0.26894}, {3, 0.04743}} {
		if got := Levels(c.gap, 400000, New(3)); math.Abs(got-c.want) > 0.004 {
			t.Errorf("gap %g: upper share %.4f, want %.4f", c.gap, got, c.want)
		}
	}
	shares := Ladder(3, 1, 400000, New(4))
	sum := 0.0
	for i, want := range []float64{0.66524, 0.24473, 0.09003} {
		sum += shares[i]
		if math.Abs(shares[i]-want) > 0.005 {
			t.Errorf("level %d has the share %.4f, want %.4f", i, shares[i], want)
		}
	}
	if math.Abs(sum-1) > 1e-9 {
		t.Errorf("the shares add up to %g", sum)
	}
}

func TestInside(t *testing.T) {
	if got := 4 * Inside(400000, New(5)); math.Abs(got-math.Pi) > 0.011 {
		t.Errorf("found %.4f for pi", got)
	}
}

func TestCheck(t *testing.T) {
	for _, c := range []struct {
		n    int
		k    float64
		want string
	}{
		{-3, 1, "copies: found -3, and a number of copies is 0 or more"},
		{30, 0, "rate constant: found 0, and it must be a number above 0"},
		{30, -0.1, "rate constant: found -0.1, and it must be a number above 0"},
		{30, math.NaN(), "rate constant: found NaN, and it must be a number above 0"},
	} {
		if err := Check(c.n, c.k); err == nil || err.Error() != c.want {
			t.Errorf("%d copies, k = %g: %v, want %q", c.n, c.k, err, c.want)
		}
	}
	if err := Check(0, 1); err != nil || len(Decay(0, 1, New(1))) != 0 {
		t.Errorf("an empty cell is allowed: %v", err)
	}
}
