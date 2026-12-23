package fit

import (
	"math"
	"strings"
	"testing"
)

func fading(p []float64, x float64) float64   { return p[0] * math.Exp(-p[1]*x) }
func straight(p []float64, x float64) float64 { return p[0] + p[1]*x }
func bent(p []float64, x float64) float64     { return p[0] * x / (p[1] + x) }
func hill(p []float64, x float64) float64 {
	d := (x - p[1]) / p[2]
	return p[0] * math.Exp(-d*d/2)
}

func near(got, want, share float64) bool { return math.Abs(got-want) <= share*math.Abs(want) }

func points(f Model, p []float64, step float64, n int) ([]float64, []float64) {
	x, y := []float64{}, []float64{}
	for i := range n {
		x = append(x, step*float64(i))
		y = append(y, f(p, step*float64(i)))
	}
	return x, y
}

// Data without noise must give the numbers that made them.
func TestTheNumbersThatMadeThem(t *testing.T) {
	for _, c := range []struct {
		name        string
		f           Model
		made, start []float64
	}{
		{"fading", fading, []float64{1, 1}, []float64{1, 0.3}},
		{"fading, a far start", fading, []float64{1, 1}, []float64{1, 6}},
		{"straight", straight, []float64{-2, 0.5}, []float64{0, 0}},
		{"bent", bent, []float64{5, 0.7}, []float64{1, 1}},
		{"hill", hill, []float64{3, 2, 0.5}, []float64{2, 1.7, 0.8}},
	} {
		x, y := points(c.f, c.made, 0.2, 21)
		r, err := Fit(c.f, x, y, c.start)
		if err != nil {
			t.Errorf("%s: %v", c.name, err)
			continue
		}
		for j := range c.made {
			if !near(r.P[j], c.made[j], 1e-7) {
				t.Errorf("%s: got %v, want %v", c.name, r.P, c.made)
			}
		}
	}
}

// The five points and the numbers were computed by hand with the sums of F3 Chapter 9:
// mean x 3, mean y 4, Sxx 10, Sxy 9, slope 0.9, constant 1.3, sum of squares 1.9, scatter 0.7958.
func TestLineByHand(t *testing.T) {
	x, y := []float64{1, 2, 3, 4, 5}, []float64{2, 3, 5, 4, 6}
	r, err := Fit(straight, x, y, []float64{0, 0})
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct {
		name      string
		got, want float64
	}{
		{"constant", r.P[0], 1.3}, {"slope", r.P[1], 0.9}, {"sum", r.Sum, 1.9},
		{"u of the constant", r.U[0], 0.834665}, {"u of the slope", r.U[1], 0.251661},
	} {
		if !near(c.got, c.want, 1e-5) {
			t.Errorf("%s: got %v, want %v", c.name, c.got, c.want)
		}
	}
	// the tie of constant and slope is -mean x/root of the mean of x squared: -3/root of 11
	if tie := Tied(straight, r.P, x); !near(tie, -3/math.Sqrt(11), 1e-6) {
		t.Errorf("tied with %v, want %v", tie, -3/math.Sqrt(11))
	}
}

func TestBadInputs(t *testing.T) {
	x, y := []float64{0, 1, 2}, []float64{1, 0.4, 0.1}
	for _, c := range []struct {
		name        string
		x, y, start []float64
		want        string
	}{
		{"a value is missing", x, y[:2], []float64{1, 1}, "found 3 values of x and 2 values of y; each point needs one of both"},
		{"no start", x, y, nil, "found no starting value; the model needs one for each of its numbers"},
		{"too few points", x[:2], y[:2], []float64{1, 1}, "found 2 points for 2 numbers; at least 3 points are needed"},
		{"a gap", x, []float64{1, math.NaN(), 0.1}, []float64{1, 1}, "point 2 (x = 1, y = NaN): the curve or the point is no number at the start [1 1]"},
		{"a start on the high plain", x[1:], []float64{0.4, 0.1}, []float64{800}, "number 1 of the model is 800 now, and no point feels it; is there a better start?"},
	} {
		f := fading
		if len(c.start) == 1 {
			f = func(p []float64, x float64) float64 { return math.Exp(-p[0] * x) }
		}
		_, err := Fit(f, c.x, c.y, c.start)
		if err == nil || err.Error() != c.want {
			t.Errorf("%s: got %v, want %s", c.name, err, c.want)
		}
	}
	twins := func(p []float64, x float64) float64 { return math.Exp(-(p[0] + p[1]) * x) }
	if _, err := Fit(twins, x, y, []float64{0.4, 0.4}); err == nil || !strings.Contains(err.Error(), "cannot tell them apart") {
		t.Errorf("two numbers that do the same: got %v", err)
	}
}

// Another unit for the time must change the constant by its factor and nothing else.
func TestAnotherUnit(t *testing.T) {
	x, y := []float64{0, 1, 2, 3, 4}, []float64{0.97, 0.75, 0.52, 0.42, 0.29}
	slow := []float64{}
	for _, v := range x {
		slow = append(slow, 60*v)
	}
	a, errA := Fit(fading, x, y, []float64{1, 0.5})
	b, errB := Fit(fading, slow, y, []float64{1, 0.5 / 60})
	if errA != nil || errB != nil {
		t.Fatal(errA, errB)
	}
	if !near(a.P[0], b.P[0], 1e-6) || !near(a.P[1], 60*b.P[1], 1e-6) || !near(a.U[1], 60*b.U[1], 1e-5) || !near(a.Sum, b.Sum, 1e-9) {
		t.Errorf("in minutes %v, in seconds %v", a, b)
	}
}
