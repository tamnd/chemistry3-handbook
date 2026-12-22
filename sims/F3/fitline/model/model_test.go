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

var clock = []float64{42, 56, 83, 111, 167}

// The five points of the vitamin C clock, fitted by hand in Sections 9.2 and 9.3 of F3.
func TestClock(t *testing.T) {
	l, err := stat.Fit(clock, []float64{46, 72, 120, 161, 227}, nil)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "B", l.B, 14237.2/9862.8, 1e-12)
	near(t, "A", l.A, -7.3, 0.05)
	near(t, "the sum of squares", l.Chi2, 223, 0.5)
	near(t, "u_B", l.ErrB, 0.087, 0.0005)
	near(t, "u_A", l.ErrA, 8.9, 0.05)
	w := World{X: clock, A: -7, B: 1.45, U: 8.6}
	near(t, "the scatter of the slopes", w.SlopeSD(), 0.087, 0.0005)
	near(t, "the scatter of the constants", w.ConstantSD(), math.Hypot(8.6/math.Sqrt(5), 91.8*w.SlopeSD()), 1e-12)
	near(t, "t95", w.T95(), 3.18, 0.005)
}

// The plans of Section 9.7 for ten fillings of a syringe, in g/mL.
func TestPlans(t *testing.T) {
	even := World{X: []float64{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}, U: 0.058}
	ends := World{X: []float64{1, 1, 1, 1, 1, 10, 10, 10, 10, 10}, U: 0.058}
	middle := World{X: []float64{1, 1, 1, 1, 5.5, 5.5, 10, 10, 10, 10}, U: 0.058}
	near(t, "spread evenly", even.SlopeSD(), 0.0064, 0.00005)
	near(t, "half at each end", ends.SlopeSD(), 0.0041, 0.00005)
	near(t, "two in the middle", middle.SlopeSD(), 0.0046, 0.00005)
}

// Simulated days follow the law: slopes and constants scatter round the truth with the exact width, the square of u from
// the residuals is right on the average, and the two intervals hold the true slope as often as Student says. All within
// four times the error of counting.
func TestLinesFollowTheLaw(t *testing.T) {
	const m = 20000
	for _, w := range []World{
		{clock, -7, 1.45, 8.6},
		{[]float64{0, 1, 5}, 2, -3, 0.5},
		{[]float64{1, 1, 1, 1, 1, 10, 10, 10, 10, 10}, 0, 1, 0.058},
		{[]float64{-3, -2, -1, 0, 1, 2, 3, 20}, 100, 0, 1},
	} {
		ls, err := w.Draw(m, 1908)
		if err != nil {
			t.Fatal(err)
		}
		var a, b, sq stat.Sample
		one, wide := 0, 0
		free, t95 := float64(len(w.X)-2), w.T95()
		for _, l := range ls {
			a.Add(l.A)
			b.Add(l.B)
			sq.Add(l.Chi2 / free)
			if math.Abs(l.B-w.B) <= l.ErrB {
				one++
			}
			if math.Abs(l.B-w.B) <= t95*l.ErrB {
				wide++
			}
		}
		near(t, "the mean slope", b.Mean(), w.B, 4*b.Err())
		near(t, "the mean constant", a.Mean(), w.A, 4*a.Err())
		near(t, "the scatter of the slopes", b.SD(), w.SlopeSD(), 4*w.SlopeSD()/math.Sqrt(2*m))
		near(t, "the scatter of the constants", a.SD(), w.ConstantSD(), 4*w.ConstantSD()/math.Sqrt(2*m))
		near(t, "u^2 from the residuals", sq.Mean(), w.U*w.U, 4*sq.Err())
		p := w.Holds(1)
		near(t, "the part inside u_B", float64(one)/m, p, 4*math.Sqrt(p*(1-p)/m))
		near(t, "the part inside t95 u_B", float64(wide)/m, 0.95, 4*math.Sqrt(0.95*0.05/m))
	}
}

func TestDraw(t *testing.T) {
	w := World{clock, -7, 1.45, 8.6}
	a, _ := w.Draw(10, 7)
	b, _ := w.Draw(25, 7)
	for i := range a {
		if a[i] != b[i] {
			t.Fatal("a longer run does not start with the shorter one")
		}
	}
	for _, bad := range []World{{[]float64{1, 2}, 0, 1, 1}, {[]float64{4, 4, 4}, 0, 1, 1}, {clock, 0, 1, 0}, {clock, math.NaN(), 1, 1}, {make([]float64, 101), 0, 1, 1}} {
		if _, err := bad.Draw(5, 1); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
	for _, lines := range []int{0, MostLines + 1} {
		if _, err := w.Draw(lines, 1); err == nil {
			t.Errorf("%d lines: no error", lines)
		}
	}
}
