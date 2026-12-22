package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// many runs the box again and again and gives the numbers of B at the time t.
func many(t *testing.T, b Box, runs int, at float64) stat.Sample {
	t.Helper()
	var s stat.Sample
	for run := range runs {
		c, err := b.Start(stat.Rand(1864, uint64(run)))
		if err != nil {
			t.Fatal(err)
		}
		for c.Next(at) >= 0 {
		}
		if c.N[A]+c.N[B] != b.A+b.B {
			t.Fatal("a molecule is lost")
		}
		s.Add(float64(c.N[B]))
	}
	return s
}

// The mean and the variance are those of the law within four standard errors, early, half way and at the end.
func TestLaw(t *testing.T) {
	const runs = 2000
	for _, b := range []Box{{0.2, 0.1, 100, 0}, {0.2, 0.1, 0, 100}, {0.5, 1.5, 30, 70}, {1, 0, 50, 0}} {
		for _, at := range []float64{0.5, 3, 40} {
			mean, variance := b.Law(at)
			s := many(t, b, runs, at)
			if e := math.Sqrt(variance / runs); math.Abs(s.Mean()-mean) > 4*e+1e-9 {
				t.Errorf("%v at %g s: mean %.3f, want %.3f +- %.3f", b, at, s.Mean(), mean, e)
			}
			// The variance of a variance has a term with the fourth moment. For a binomial law with this many molecules it
			// changes the error by some percent, and more when B is rare or nearly sure.
			if variance < 0.5 {
				continue
			}
			if e := variance * math.Sqrt(2.0/runs+1/(variance*runs)); math.Abs(s.Var()-variance) > 4*e {
				t.Errorf("%v at %g s: variance %.3f, want %.3f +- %.3f", b, at, s.Var(), variance, e)
			}
		}
	}
}

// At the end the ratio of the means is kf/kb, and the number of molecules does not matter for it, nor does the start.
func TestRatio(t *testing.T) {
	for _, b := range []Box{{0.2, 0.1, 1000, 0}, {0.2, 0.1, 0, 1000}, {0.4, 0.2, 60, 0}} {
		const runs = 500
		n := float64(b.A + b.B)
		s := many(t, b, runs, 60)
		ratio := s.Mean() / (n - s.Mean())
		// ratio = m/(n - m), so its error is n/(n - m)^2 times that of the mean.
		if e := n / ((n - s.Mean()) * (n - s.Mean())) * s.Err(); math.Abs(ratio-2) > 4*e {
			t.Errorf("%v: ratio %.4f +- %.4f, want 2", b, ratio, e)
		}
	}
}

// At rest the two directions run on, equally fast: in a long time as many changes go one way as the other, and there are
// kf <A> of them in each second.
func TestStillRunning(t *testing.T) {
	b := Box{0.2, 0.1, 1000, 2000}
	c, _ := b.Start(stat.Rand(1, 1))
	const end = 500.0
	var n [2]int
	for {
		step := c.Next(end)
		if step < 0 {
			break
		}
		n[step]++
	}
	want := 200 * end
	for step, k := range n {
		if math.Abs(float64(k)-want) > 5*math.Sqrt(want) {
			t.Errorf("direction %d: %d changes, want %g", step, k, want)
		}
	}
	if n[Forward]-n[Backward] != c.N[B]-b.B {
		t.Error("the changes do not add up")
	}
}

func TestBad(t *testing.T) {
	for _, b := range []Box{{0, 0, 1, 0}, {-1, 1, 1, 0}, {1, 1, 0, 0}, {1, 1, -1, 5}, {math.NaN(), 1, 1, 0}, {math.Inf(1), 1, 1, 0}} {
		if _, err := b.Start(stat.Rand(1, 1)); err == nil {
			t.Errorf("%v: no error", b)
		}
	}
}
