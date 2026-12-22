package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func orbital(t *testing.T, w Well, n, l, points int) *Orbital {
	t.Helper()
	o, err := w.Solve(n, l, points)
	if err != nil {
		t.Fatal(err)
	}
	return o
}

func near(t *testing.T, what string, got, want, tolerance float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tolerance) {
		t.Errorf("%s: %.10g, want %.10g", what, got, want)
	}
}

// Every level is -Z^2/(2n^2), the mean distance is (3n^2 - l(l+1))/(2Z), and the number of nodes is n - l - 1.
func TestNucleus(t *testing.T) {
	for _, z := range []float64{1, 2, 26} {
		for n := 1; n <= 6; n++ {
			for l := range n {
				o := orbital(t, Well{Charge: z}, n, l, 4000)
				near(t, "energy, relative", o.Energy/(z*z)*float64(2*n*n), -1, 1e-6)
				near(t, "mean distance, relative", o.Mean()*z*2/float64(3*n*n-l*(l+1)), 1, 1e-5)
				near(t, "kink", o.Kink/z, 0, 1e-3)
				if k := o.Nodes(); k != n-l-1 {
					t.Errorf("n = %d, l = %d: %d nodes", n, l, k)
				}
				if l == n-1 {
					near(t, "peak, relative", o.Peak()*z/float64(n*n), 1, 1e-5)
				}
			}
		}
	}
}

// The curves of 1s, 2s and 2p against their formulas, and the part inside: 1 - (1 + 2r + 2r^2) e^(-2r) for 1s.
func TestCurves(t *testing.T) {
	for _, x := range []struct {
		n, l int
		u    func(r float64) float64
	}{
		{1, 0, func(r float64) float64 { return 2 * r * math.Exp(-r) }},
		{2, 0, func(r float64) float64 { return r * (1 - r/2) * math.Exp(-r/2) / math.Sqrt2 }},
		{2, 1, func(r float64) float64 { return r * r * math.Exp(-r/2) / math.Sqrt(24) }},
	} {
		o := orbital(t, Well{Charge: 1}, x.n, x.l, 4000)
		for r := 0.01; r < 25; r *= 1.1 {
			u, _ := o.At(r)
			near(t, "u", u, x.u(r), 1e-5)
		}
	}
	o := orbital(t, Well{Charge: 1}, 1, 0, 4000)
	for r := 0.01; r < 12; r *= 1.1 {
		_, in := o.At(r)
		near(t, "inside", in, 1-(1+2*r+2*r*r)*math.Exp(-2*r), 1e-5)
		near(t, "distance", o.Distance(in), r, 1e-6*r)
	}
}

// Twice as many points make the error of the energy about 16 times smaller, as the method promises.
func TestOrder(t *testing.T) {
	for _, x := range [][2]int{{2, 0}, {3, 1}, {4, 2}} {
		want := -1 / float64(2*x[0]*x[0])
		a := orbital(t, Well{Charge: 1}, x[0], x[1], 201).Energy - want
		b := orbital(t, Well{Charge: 1}, x[0], x[1], 401).Energy - want
		if q := a / b; q < 13 || q > 19 {
			t.Errorf("n = %d, l = %d: the errors %g and %g have the ratio %g", x[0], x[1], a, b, q)
		}
	}
}

// In a well with a soft centre the levels with the same n and another l are no longer equal, every level lies higher than
// in the atom, and a very soft centre is a spring: the levels are Z/s^3 = k and -Z/s + sqrt(k) (2 nodes + l + 3/2).
func TestSoft(t *testing.T) {
	w := Well{Charge: 1, Soft: 0.5}
	s, p := orbital(t, w, 2, 0, 4000), orbital(t, w, 2, 1, 4000)
	if !(s.Energy > -0.125 && p.Energy > -0.125 && p.Energy < s.Energy) {
		t.Errorf("2s at %g and 2p at %g", s.Energy, p.Energy)
	}
	if s.Nodes() != 1 || p.Nodes() != 0 {
		t.Error("nodes")
	}
	// The next term of the spring is about 1/s^2, so with s = 10^4 the two agree to a part of the spacing.
	w = Well{Charge: 1, Soft: 1e4}
	for _, x := range [][2]int{{1, 0}, {2, 1}, {2, 0}, {3, 2}} {
		o := orbital(t, w, x[0], x[1], 20000)
		k := math.Sqrt(1 / math.Pow(w.Soft, 3))
		near(t, "spring", (o.Energy+1/w.Soft)/k, float64(2*(x[0]-x[1]-1)+x[1])+1.5, 0.1)
	}
}

// The dots follow the density: the distances (chi^2 in ten shells with equal chances), and the mean squares of the
// directions, which are known: z^2/r^2 is 3/5 for pz, 1/5 for px and py, and 11/21 for d with m = 0.
func TestDots(t *testing.T) {
	const count = 20000
	for i, x := range []struct {
		n, l, m int
		square  [3]float64
	}{
		{1, 0, 0, [3]float64{1 / 3.0, 1 / 3.0, 1 / 3.0}},
		{2, 1, 0, [3]float64{0.2, 0.2, 0.6}},
		{2, 1, 1, [3]float64{0.6, 0.2, 0.2}},
		{2, 1, -1, [3]float64{0.2, 0.6, 0.2}},
		{3, 2, 0, [3]float64{5 / 21.0, 5 / 21.0, 11 / 21.0}},
		{3, 2, 2, [3]float64{3 / 7.0, 3 / 7.0, 1 / 7.0}},
	} {
		o := orbital(t, Well{Charge: 1}, x.n, x.l, 4000)
		dots, err := o.Dots(x.m, count, stat.Rand(1926, uint64(i)))
		if err != nil {
			t.Fatal(err)
		}
		shells := make([]int, 10)
		want := make([]float64, 10)
		for k := range want {
			want[k] = count / 10
		}
		var square [3]stat.Sample
		plus := 0
		for _, d := range dots {
			r := math.Sqrt(d.X*d.X + d.Y*d.Y + d.Z*d.Z)
			_, in := o.At(r)
			shells[min(9, int(in*10))]++
			square[0].Add(d.X * d.X / (r * r))
			square[1].Add(d.Y * d.Y / (r * r))
			square[2].Add(d.Z * d.Z / (r * r))
			if d.Sign > 0 {
				plus++
			}
		}
		if chi, _ := stat.ChiSquare(shells, want); chi > 28 {
			t.Errorf("%v: chi^2 = %g for ten shells", x, chi)
		}
		for k := range square {
			near(t, "mean square of a direction", square[k].Mean(), x.square[k], 4*square[k].Err())
		}
		if x.n == 1 && plus != count {
			t.Error("1s has a place with the other sign")
		}
		if x.l == 1 && math.Abs(float64(plus)-count/2) > 300 {
			t.Errorf("%v: %d dots of %d have the sign +", x, plus, count)
		}
	}
}

func TestBad(t *testing.T) {
	for _, x := range []struct {
		w            Well
		n, l, points int
	}{{Well{1, 0}, 0, 0, 1000}, {Well{1, 0}, 2, 2, 1000}, {Well{1, 0}, 1, -1, 1000}, {Well{0, 0}, 1, 0, 1000}, {Well{-1, 0}, 1, 0, 1000}, {Well{1, -1}, 1, 0, 1000},
		{Well{1, 0}, 1, 0, 5}, {Well{math.NaN(), 0}, 1, 0, 1000}, {Well{1, math.Inf(1)}, 1, 0, 1000}} {
		if _, err := x.w.Solve(x.n, x.l, x.points); err == nil {
			t.Errorf("%v: no error", x)
		}
	}
	if _, err := orbital(t, Well{Charge: 1}, 2, 1, 1000).Dots(2, 5, stat.Rand(1, 1)); err == nil {
		t.Error("m = 2 with l = 1: no error")
	}
}
