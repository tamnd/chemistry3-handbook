package model

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.10g, want %.10g within %g", what, got, want, tol)
	}
}

// The numbers of Section 3.3 of F2: 1/e after one air change, and the table of ex:eha-after-a-spill in minutes.
func TestText(t *testing.T) {
	for _, c := range []struct{ changes, e, one float64 }{{6, 10, 46}, {8, 7.5, 35}, {12, 5, 23}} {
		b := Box{Changes: c.changes, Slow: 1}
		left, _ := b.Left(1 / c.changes)
		near(t, "after one air change", left, 1/math.E, 1e-15)
		near(t, "minutes to 37 percent", 60*b.Until(1/math.E), c.e, 1e-9)
		near(t, "minutes to 1 percent", 60*b.Until(0.01), c.one, 0.5)
	}
	near(t, "ten steps of one tenth", math.Pow(0.9, 10), 0.35, 0.005)
	near(t, "six hundred steps", math.Pow(1-1.0/600, 600), 0.37, 0.005)
}

// The box with a corner against small steps of the two balances, and the vapour that has left against the flow to the fan.
func TestCorner(t *testing.T) {
	for _, b := range []Box{{6, 0.1, 1}, {6, 0.5, 20}, {12, 0.3, 0.2}, {1, 0.9, 1000}} {
		out, in := b.Changes/(1-b.Corner), b.Slow*b.Corner/(1-b.Corner)
		slope := func(x, y float64) (float64, float64) { return -out*x + in*(y-x), b.Slow * (x - y) }
		x, y, gone := 1.0, 1.0, 0.0
		const steps = 200000
		h := 2 / b.Changes / steps
		for range steps {
			dx, dy := slope(x, y)
			mx, my := x+h/2*dx, y+h/2*dy
			dx, dy = slope(mx, my)
			gone += h * b.Changes * mx
			x, y = x+h*dx, y+h*dy
		}
		left, corner := b.Left(2 / b.Changes)
		near(t, "left by small steps", (1-b.Corner)*x+b.Corner*y, left, 1e-7)
		near(t, "the corner by small steps", y, corner, 1e-7)
		near(t, "nothing is lost", left+gone, 1, 1e-7)
	}
	// A corner that changes its air very fast is no corner.
	left, _ := Box{6, 0.3, 1000}.Left(1.0 / 6)
	near(t, "a fast corner", left, 1/math.E, 0.002)
}

// The molecules follow the exact part that is left, within four times the scatter of counting.
func TestMolecules(t *testing.T) {
	const n = 100000
	for _, b := range []Box{{6, 0, 1}, {6, 0.1, 1}, {10, 0.4, 5}} {
		ts, err := b.Escape(n, 1998)
		if err != nil {
			t.Fatal(err)
		}
		for _, changes := range []float64{0.5, 1, 2, 3, 5} {
			at := changes / b.Changes
			k := 0
			for _, s := range ts {
				if s > at {
					k++
				}
			}
			p, _ := b.Left(at)
			near(t, "the part of the molecules", float64(k)/n, p, 4*math.Sqrt(p*(1-p)/n))
		}
	}
}

func TestBad(t *testing.T) {
	for _, b := range []Box{{0, 0, 1}, {6, -0.1, 1}, {6, 0.95, 1}, {6, 0.1, 0}, {math.NaN(), 0, 1}} {
		if _, err := b.Escape(5, 1); err == nil {
			t.Errorf("%v: no error", b)
		}
	}
	for _, n := range []int{0, MostMolecules + 1} {
		if _, err := (Box{6, 0, 1}).Escape(n, 1); err == nil {
			t.Errorf("%d molecules: no error", n)
		}
	}
}
