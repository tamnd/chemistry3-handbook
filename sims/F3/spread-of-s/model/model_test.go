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

// The values of Table E.1 of the Guide to the expression of uncertainty in measurement (JCGM 100:2008): the scatter of s
// as a part of its mean, in percent.
func TestGuide(t *testing.T) {
	for n, want := range map[int]float64{2: 76, 3: 52, 4: 42, 5: 36, 10: 24, 20: 16, 30: 13, 50: 10} {
		l := Law{n}
		near(t, "the table of the guide", 100*l.SD()/l.Mean(), want, 0.6)
	}
}

// The two shares in Section 3.5 of F3, and the closed forms for two and three readings.
func TestShares(t *testing.T) {
	near(t, "three readings, below sigma", Law{3}.Below(1), 0.63, 0.005)
	near(t, "three readings, below half of it", Law{3}.Below(0.5), 0.22, 0.005)
	for s := 0.1; s < 4; s += 0.1 {
		near(t, "two readings", Law{2}.Below(s), math.Erf(s/math.Sqrt2), 1e-14)
		near(t, "three readings", Law{3}.Below(s), 1-math.Exp(-s*s), 1e-14)
		near(t, "five readings", Law{5}.Below(s), 1-(1+2*s*s)*math.Exp(-2*s*s), 1e-13)
	}
}

// The share is the area under the density, the whole area is 1, and the mean from the area is the formula.
func TestArea(t *testing.T) {
	for _, n := range []int{2, 3, 4, 7, 20, 50, 100} {
		l := Law{n}
		const steps = 60000
		const d = 6.0 / steps
		area, mean := 0.0, 0.0
		for i := range steps {
			s := (float64(i) + 0.5) * d
			area += d * l.Density(s)
			mean += d * s * l.Density(s)
			if i%5000 == 4999 {
				near(t, "area", area, l.Below(s+d/2), 1e-7)
			}
		}
		near(t, "the whole area", area, 1, 1e-6)
		near(t, "the mean", mean, l.Mean(), 1e-6)
	}
	near(t, "the largest N at the middle", Law{100}.Below(1), 0.519, 0.001)
}

// Simulated samples follow the law: chi^2 over bins that expect 100 samples each, the mean of s, and the mean of s^2.
func TestSamplesFollowTheLaw(t *testing.T) {
	const m = 40000
	for _, n := range []int{2, 3, 5, 10, 30} {
		l := Law{n}
		xs, err := Draw(n, m, 1908)
		if err != nil {
			t.Fatal(err)
		}
		got := make([]int, 60)
		want := make([]float64, len(got))
		var s, sq stat.Sample
		for _, x := range xs {
			got[min(int(x.S/0.05), len(got)-1)]++
			s.Add(x.S)
			sq.Add(x.S * x.S)
		}
		for i := range want {
			want[i] = m * (l.Below(float64(i+1)*0.05) - l.Below(float64(i)*0.05))
		}
		want[len(want)-1] = m * (1 - l.Below(float64(len(want)-1)*0.05))
		chi2, groups := stat.ChiSquare(got, want)
		if free := float64(groups - 1); chi2 > free+4*math.Sqrt(2*free) {
			t.Errorf("%d readings: chi^2 is %.1f for %d groups", n, chi2, groups)
		}
		near(t, "the mean of s", s.Mean(), l.Mean(), 4*s.Err())
		near(t, "the scatter of s", s.SD(), l.SD(), 0.02*l.SD())
		near(t, "the mean of s^2", sq.Mean(), 1, 4*sq.Err())
	}
}

func TestDraw(t *testing.T) {
	a, _ := Draw(4, 10, 7)
	b, _ := Draw(4, 25, 7)
	for i, x := range a {
		if x.S != b[i].S {
			t.Fatal("a longer run does not start with the shorter one")
		}
		mean, sq := 0.0, 0.0
		for _, v := range x.Readings {
			mean += v / 4
		}
		for _, v := range x.Readings {
			sq += (v - mean) * (v - mean) / 3
		}
		near(t, "s by hand", x.S, math.Sqrt(sq), 1e-14)
	}
	for _, bad := range [][2]int{{1, 5}, {101, 5}, {3, 0}, {3, MostSamples + 1}} {
		if _, err := Draw(bad[0], bad[1], 1); err == nil {
			t.Errorf("%v: no error", bad)
		}
	}
}
