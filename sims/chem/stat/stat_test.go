package stat

import (
	"fmt"
	"math"
	"os"
	"strings"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", what, got, want)
	}
}

func TestSample(t *testing.T) {
	var s Sample
	for _, x := range []float64{2, 4, 4, 4, 5, 5, 7, 9} {
		s.Add(1e9 + x) // a large offset takes the digits of a naive sum of squares
	}
	near(t, "mean", s.Mean()-1e9, 5, 1e-6)
	near(t, "variance", s.Var(), 32.0/7, 1e-6)
	near(t, "standard error", s.Err(), math.Sqrt(32.0/7/8), 1e-7)
}

// The points (0, 1), (1, 3), (2, 4), (3, 4) by hand: B = 5/5 = 1, A = 1.5, chi^2 = 1, so ErrB = sqrt(0.5/5) and
// ErrA = sqrt(0.5 (1/4 + 9/4/5)).
func TestFit(t *testing.T) {
	x, y := []float64{0, 1, 2, 3}, []float64{1, 3, 4, 4}
	l, err := Fit(x, y, nil)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "B", l.B, 1, 1e-14)
	near(t, "A", l.A, 1.5, 1e-14)
	near(t, "chi^2", l.Chi2, 1, 1e-14)
	near(t, "ErrB", l.ErrB, math.Sqrt(0.1), 1e-14)
	near(t, "ErrA", l.ErrA, math.Sqrt(0.35), 1e-14)
	w, err := Fit(x, y, []float64{1, 1, 1, 1})
	if err != nil {
		t.Fatal(err)
	}
	near(t, "ErrB with bars", w.ErrB, math.Sqrt(1.0/5), 1e-14)
	// Two points with a very small bar fix the line.
	w, _ = Fit(x, y, []float64{1e-6, 1e-6, 1, 1})
	near(t, "B of the first two points", w.B, 2, 1e-9)
	for _, bad := range [][2][]float64{{{1, 2}, {1, 2}}, {{1, 1, 1}, {1, 2, 3}}, {{1, 2, 3}, {1, 2}}} {
		if _, err := Fit(bad[0], bad[1], nil); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}

func TestChiSquare(t *testing.T) {
	// The groups are {10}, {6 + 5} and {7}: chi^2 = 4/10 + 1/11 + 0, and the rest 1 of 2 goes to the last group.
	chi2, n := ChiSquare([]int{12, 6, 4, 7, 1}, []float64{10, 4, 7, 7, 2})
	near(t, "groups", float64(n), 3, 0)
	near(t, "chi^2", chi2, 4.0/10+1.0/11+1.0/9, 1e-12)
}

// The generator gives the exponential and the uniform law, and two runs of one seed differ.
func TestRand(t *testing.T) {
	r := Rand(1, 0)
	var e, u Sample
	for range 200000 {
		e.Add(r.ExpFloat64())
		u.Add(r.Float64())
	}
	near(t, "mean of the exponential law", e.Mean(), 1, 4/math.Sqrt(200000))
	near(t, "variance of the uniform law", u.Var(), 1.0/12, 4*math.Sqrt(1.0/180/200000))
	if Rand(1, 0).Uint64() != Rand(1, 0).Uint64() || Rand(1, 0).Uint64() == Rand(1, 1).Uint64() {
		t.Error("the seed and the run do not fix the numbers")
	}
}

// The closed forms for 1, 2, 3 and 4 degrees of freedom, the bell as the limit, and the values of t95 that every table
// has.
func TestStudent(t *testing.T) {
	for x := 0.0; x < 20; x += 0.37 {
		near(t, "1 degree", Student(x, 1), 2/math.Pi*math.Atan(x), 1e-14)
		near(t, "2 degrees", Student(x, 2), x/math.Sqrt(2+x*x), 1e-14)
		near(t, "3 degrees", Student(x, 3), 2/math.Pi*(math.Atan(x/math.Sqrt(3))+math.Sqrt(3)*x/(3+x*x)), 1e-14)
		near(t, "4 degrees", Student(x, 4), x*(6+x*x)/math.Pow(4+x*x, 1.5), 1e-14)
	}
	near(t, "the bell", Student(1.96, 100000), math.Erf(1.96/math.Sqrt2), 1e-5)
	for free, want := range map[int]float64{1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 9: 2.262, 19: 2.093, 30: 2.042} {
		near(t, "t95", StudentFactor(0.95, free), want, 0.0006)
	}
	for _, bad := range []float64{Student(1, 0), StudentFactor(0, 3), StudentFactor(1, 3), StudentFactor(0.5, 0)} {
		if !math.IsNaN(bad) {
			t.Errorf("got %g, want no number", bad)
		}
	}
}

// The 36 pairs of the reference set Norris against the line that NIST certifies. The pairs are under copyright and are not
// in this repository, so the test needs the file Norris.dat from https://www.itl.nist.gov/div898/strd/lls/data/Norris.shtml
// and its path in the variable NORRIS. Without it the test is skipped.
func TestNorris(t *testing.T) {
	path := os.Getenv("NORRIS")
	if path == "" {
		t.Skip("no file in NORRIS")
	}
	b, err := os.ReadFile(path)
	if err != nil {
		t.Fatal(err)
	}
	var x, y []float64
	for _, l := range strings.Split(string(b), "\n")[60:] {
		var u, v float64
		if n, _ := fmt.Sscan(l, &v, &u); n == 2 {
			x, y = append(x, u), append(y, v)
		}
	}
	if len(x) != 36 {
		t.Fatalf("read %d pairs, want 36", len(x))
	}
	l, err := Fit(x, y, nil)
	if err != nil {
		t.Fatal(err)
	}
	for _, c := range []struct {
		what      string
		got, want float64
	}{
		{"A", l.A, -0.262323073774029}, {"B", l.B, 1.00211681802045},
		{"ErrA", l.ErrA, 0.232818234301152}, {"ErrB", l.ErrB, 0.429796848199937e-3},
		{"the scatter", math.Sqrt(l.Chi2 / 34), 0.884796396144373},
	} {
		near(t, c.what, c.got/c.want, 1, 1e-11)
		t.Logf("%s: %.15g, certified %.15g", c.what, c.got, c.want)
	}
}
