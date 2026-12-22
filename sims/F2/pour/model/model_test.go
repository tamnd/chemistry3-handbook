package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.10g, want %.10g within %g", what, got, want, tol)
	}
}

// The numbers of the plan and of Chapter 4 of F2: a slip of 3 mL, the ten pours of the opening, and the ten strokes of the
// exercise exr:wei-ten-strokes.
func TestText(t *testing.T) {
	jug := Tool{1, 3, 0}
	near(t, "1 pour", jug.One(), 3, 0)
	for n, want := range map[int]float64{4: 1.5, 10: 0.95, 100: 0.3} {
		near(t, "the mean of many", jug.OfMean(n), want, 0.002)
	}
	near(t, "the ten pours", Tool{1, 2.7, -2.4}.OfMean(10), 0.85, 0.005)
	syringe := Tool{10, 0.1, 0.1}
	near(t, "ten strokes", syringe.One(), 0.32, 0.005)
	near(t, "ten wrong lines", syringe.Lean(), 1, 1e-15)
}

// Without a lean the exact part is the law of Student. With a very large one every test catches the tool.
func TestCatches(t *testing.T) {
	for _, n := range []int{2, 3, 5, 10, 100, 1000} {
		near(t, "a true line", Tool{1, 2, 0}.Catches(n), 1-stat.Student(Caught, n-1), 1e-6)
	}
	near(t, "a line far off", Tool{1, 1, 20}.Catches(10), 1, 1e-9)
	near(t, "up or down", Tool{1, 2, 1.5}.Catches(10), Tool{1, 2, -1.5}.Catches(10), 0)
}

// Simulated tests follow the law: the middle and the scatter of the means, the scatter of one pour, and the part that is
// caught, all within four times the error of counting.
func TestTestsFollowTheLaw(t *testing.T) {
	const m = 20000
	for _, c := range []struct {
		tool Tool
		n    int
	}{{Tool{1, 3, 0}, 4}, {Tool{1, 2.7, -2.4}, 10}, {Tool{1, 1.6, -2.4}, 5}, {Tool{10, 0.1, 0.1}, 3}, {Tool{4, 0.5, 0.05}, 10}} {
		ts, err := c.tool.Run(c.n, m, 1959)
		if err != nil {
			t.Fatal(err)
		}
		var means, sq stat.Sample
		caught := 0
		for _, x := range ts {
			means.Add(x.Mean)
			sq.Add(x.S * x.S)
			if x.Catches(c.n) {
				caught++
			}
		}
		near(t, "the middle", means.Mean(), 100+c.tool.Lean(), 4*means.Err())
		near(t, "the scatter of the mean", means.SD(), c.tool.OfMean(c.n), 4*c.tool.OfMean(c.n)/math.Sqrt(2*m))
		near(t, "the square of the scatter of one pour", sq.Mean(), c.tool.One()*c.tool.One(), 4*sq.Err())
		p := c.tool.Catches(c.n)
		near(t, "the part caught", float64(caught)/m, p, 4*math.Sqrt(p*(1-p)/m))
	}
}

func TestRun(t *testing.T) {
	tool := Tool{2, 1, 0.5}
	a, _ := tool.Run(4, 10, 7)
	b, _ := tool.Run(4, 25, 7)
	for i := range a {
		if a[i] != b[i] {
			t.Fatal("a longer run does not start with the shorter one")
		}
	}
	for _, bad := range []struct {
		tool     Tool
		n, tests int
	}{{Tool{1, 1, 0}, 1, 5}, {Tool{1, 1, 0}, 1001, 5}, {Tool{0, 1, 0}, 4, 5}, {Tool{1, 0, 0}, 4, 5}, {Tool{1, math.NaN(), 0}, 4, 5},
		{Tool{1, 1, 101}, 4, 5}, {Tool{1, 1, 0}, 4, 0}, {Tool{100, 1, 0}, 100, 100000}} {
		if _, err := bad.tool.Run(bad.n, bad.tests, 1); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}
