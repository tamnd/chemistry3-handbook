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

// The numbers of Sections 3.4 and 3.6 of F3: 25 readings give one fifth, and the coins of one euro, where one coin
// scatters by 0.0344 g, a package by 0.0073 g and the mean of 250 coins by 0.0076 g.
func TestText(t *testing.T) {
	near(t, "25 readings", Law{N: 25}.SD(), 0.2, 1e-15)
	near(t, "the rod in groups of four", 0.00304*Law{N: 4}.SD(), 0.0015, 0.00005)
	coin := 0.0344
	near(t, "250 coins without a push", coin*Law{N: 250}.SD(), 0.0022, 0.00005)
	near(t, "250 coins of one package", coin*Law{250, 0.0073 / coin}.SD(), 0.0076, 0.00005)
	near(t, "80 coins of one package", coin*Law{80, 0.0073 / coin}.SD(), 0.0083, 0.00005)
	near(t, "the floor", coin*Law{MostReadings, 0.0073 / coin}.SD(), 0.0074, 0.00005)
}

func TestHolds(t *testing.T) {
	near(t, "two readings", Law{N: 2}.Holds(1), 0.5, 1e-14)
	near(t, "three readings", Law{N: 3}.Holds(1), 1/math.Sqrt(3), 1e-14)
	near(t, "many readings", Law{N: MostReadings}.Holds(1), math.Erf(1/math.Sqrt2), 3e-4)
	for _, n := range []int{2, 3, 10, 100} {
		l := Law{N: n}
		near(t, "the interval of 95", l.Holds(l.T95()), 0.95, 1e-12)
	}
}

// Simulated people follow the law, with a push and without: the scatter of the means, and the parts with the true value
// inside the two intervals, all within four times the error of counting.
func TestPeopleFollowTheLaw(t *testing.T) {
	const m = 20000
	for _, l := range []Law{{2, 0}, {3, 0}, {4, 0}, {10, 0}, {25, 0}, {4, 0.5}, {30, 0.25}} {
		rs, err := Draw(l.N, m, l.Push, 1998)
		if err != nil {
			t.Fatal(err)
		}
		var means, sq stat.Sample
		one, wide := 0, 0
		t95 := l.T95()
		for _, r := range rs {
			means.Add(r.Mean)
			sq.Add(r.S * r.S)
			if r.Holds(1, l.N) {
				one++
			}
			if r.Holds(t95, l.N) {
				wide++
			}
		}
		near(t, "the mean of the means", means.Mean(), 0, 4*means.Err())
		near(t, "the scatter of the means", means.SD(), l.SD(), 4*l.SD()/math.Sqrt(2*m))
		near(t, "the mean of s^2", sq.Mean(), 1, 4*sq.Err())
		for _, c := range []struct {
			got int
			k   float64
		}{{one, 1}, {wide, t95}} {
			p := l.Holds(c.k)
			near(t, "the part that holds the true value", float64(c.got)/m, p, 4*math.Sqrt(p*(1-p)/m))
		}
	}
}

func TestDraw(t *testing.T) {
	a, _ := Draw(4, 10, 0.5, 7)
	b, _ := Draw(4, 25, 0.5, 7)
	for i := range a {
		if a[i] != b[i] {
			t.Fatal("a longer run does not start with the shorter one")
		}
	}
	for _, bad := range []struct {
		n, people int
		push      float64
	}{{1, 5, 0}, {1001, 5, 0}, {3, 0, 0}, {3, MostPeople + 1, 0}, {1000, 30000, 0}, {3, 5, -1}, {3, 5, math.NaN()}} {
		if _, err := Draw(bad.n, bad.people, bad.push, 1); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}
