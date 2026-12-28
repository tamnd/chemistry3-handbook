package spectrum

import (
	"math"
	"testing"
)

func near(a, b, limit float64) bool { return math.Abs(a-b) <= limit }

func steps(from, to, by float64) (at []float64) {
	for v := from; v <= to; v += by {
		at = append(at, v)
	}
	return at
}

// One km/mol is an area of 43.43 L/(mol cm) times 1/cm. The top of a line of 74 km/mol
// with a width of 20 is 43.43*74/(pi*10) = 102.3.
func TestCurve(t *testing.T) {
	one := []Line{{1800, 74}}
	y := Curve(one, 0.5, 20, []float64{900, 910, 890, 930})
	for i, want := range []float64{102.30, 51.15, 51.15, 10.23} {
		if !near(y[i], want, 0.01) {
			t.Errorf("place %d: %.3f, want %.2f", i, y[i], want)
		}
	}
	var area float64
	for _, h := range Curve(one, 1, 10, steps(0, 10000, 1)) {
		area += h
	}
	if want := 100 / math.Ln10 * 74; !near(area, want, 0.005*want) {
		t.Errorf("area %.1f, want nearly %.1f", area, want)
	}
}

// With a pencil: bands 9 and 21, computed 10 and 20: (90+420)/(100+400) = 1.02.
// What is left is -1.2 and 0.6, so the spread is the root of 1.8.
func TestBestFactor(t *testing.T) {
	bands, computed := []float64{9, 21}, []float64{10, 20}
	f := BestFactor(bands, computed)
	if !near(f, 1.02, 1e-12) || !near(Spread(bands, computed, f), math.Sqrt(1.8), 1e-12) {
		t.Errorf("factor %.4f with the spread %.4f", f, Spread(bands, computed, f))
	}
	for _, g := range []float64{f - 0.001, f + 0.001} {
		if Spread(bands, computed, g) <= Spread(bands, computed, f) {
			t.Errorf("the factor %.4f is better than the best", g)
		}
	}
}

func TestLikeness(t *testing.T) {
	cases := []struct {
		name string
		a, b []float64
		want float64
	}{
		{"the same", []float64{1, 2, 0}, []float64{1, 2, 0}, 1},
		{"three times as high", []float64{1, 2, 0}, []float64{3, 6, 0}, 1},
		{"no overlap", []float64{1, 0}, []float64{0, 5}, 0},
		{"three and four", []float64{1, 0}, []float64{3, 4}, 0.6},
	}
	for _, c := range cases {
		if got := Likeness(c.a, c.b); !near(got, c.want, 1e-12) {
			t.Errorf("%s: %.4f, want %.4f", c.name, got, c.want)
		}
	}
}

// Two lines that are 40 apart stay two bands with a width of 20 and become one with 100.
func TestWidthHides(t *testing.T) {
	two := []Line{{1000, 50}, {1040, 50}}
	at := []float64{1000, 1020, 1040}
	if y := Curve(two, 1, 20, at); y[1] >= y[0] {
		t.Error("a narrow width should show a valley")
	}
	if y := Curve(two, 1, 100, at); y[1] <= y[0] {
		t.Error("a large width should hide the valley")
	}
}

func TestThrough(t *testing.T) {
	l := Through([]float64{180, 130, 0}, []float64{8, 55.5, 179}) // 179 - 0.95*sigma
	if !near(l.A, 179, 1e-9) || !near(l.B, 0.95, 1e-9) || !near(l.Shift(100), 84, 1e-9) {
		t.Errorf("found %+v", l)
	}
}
