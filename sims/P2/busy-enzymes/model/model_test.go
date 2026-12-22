package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

var standard = Box{Enzymes: 10, Substrate: 1000, On: 0.01, Off: 1, Cat: 1}

// With 100 molecules of substrate for each enzyme or more, the rate is that of the saturation formula within 3 percent and
// within four standard errors and the half percent that the substrate loses on the way.
func TestSaturation(t *testing.T) {
	for i, b := range []Box{
		{Enzymes: 1, Substrate: 100, On: 0.01, Off: 1, Cat: 1},
		{Enzymes: 2, Substrate: 200, On: 0.01, Off: 1, Cat: 1},
		standard,
		{Enzymes: 10, Substrate: 5000, On: 0.01, Off: 1, Cat: 1},
		{Enzymes: 3, Substrate: 300, On: 0.01, Off: 0.1, Cat: 5},
		{Enzymes: 3, Substrate: 300, On: 0.05, Off: 20, Cat: 2},
	} {
		var s stat.Sample
		const part = 0.01
		for run := range int(40000 / (part * float64(b.Substrate))) {
			v, err := b.Rate(part, stat.Rand(1913, uint64(i)<<32+uint64(run)))
			if err != nil {
				t.Fatal(err)
			}
			s.Add(v)
		}
		want := b.Law(float64(b.Substrate))
		if q := s.Mean() / want; math.Abs(q-1) > 0.03 || math.Abs(s.Mean()-want) > 4*s.Err()+0.015*want {
			t.Errorf("%+v: %g +- %g conversions per second, the formula has %g", b, s.Mean(), s.Err(), want)
		}
	}
}

// ends gives the free substrate and product of many boxes at the time end.
func ends(t *testing.T, b Box, runs int, end float64) (s, p stat.Sample) {
	t.Helper()
	for run := range runs {
		c, err := b.Start(stat.Rand(7, uint64(run)))
		if err != nil {
			t.Fatal(err)
		}
		for c.Next(end) >= 0 {
		}
		if c.N[S]+c.N[P]+c.N[ES] != b.Substrate || c.N[E]+c.N[ES] != b.Enzymes {
			t.Fatalf("a molecule is lost: %v", c.N)
		}
		s.Add(float64(c.N[S]))
		p.Add(float64(c.N[P]))
	}
	return s, p
}

// A reaction that can go back ends at the same mixture with and without the enzymes: P/S = K for the free molecules. The
// box with enzymes is there after a time at which the box without them is still far away.
func TestSameEnd(t *testing.T) {
	for _, k := range []float64{0.5, 2, 9} {
		with := Box{Enzymes: 10, Substrate: 300, On: 0.01, Off: 1, Cat: 1, K: k, Alone: 0.002}
		without := with
		without.Enzymes = 0
		const runs = 300
		check := func(name string, b Box, end float64) {
			s, p := ends(t, b, runs, end)
			// P - K S has the mean 0 at rest. S and P go up and down against each other, so their errors add.
			if d, e := p.Mean()-k*s.Mean(), p.Err()+k*s.Err(); math.Abs(d) > 4*e {
				t.Errorf("K = %g %s: P/S = %g", k, name, p.Mean()/s.Mean())
			}
		}
		slow := 12 / (without.Alone * (1 + 1/k))
		check("without enzymes", without, slow)
		check("with enzymes", with, slow)
		sW, pW := ends(t, with, runs, slow/8)
		sO, pO := ends(t, without, runs, slow/40)
		if q := pW.Mean() / sW.Mean() / k; q < 0.8 {
			t.Errorf("K = %g: with enzymes P/S is only %g of K after an eighth of the time", k, q)
		}
		if q := pO.Mean() / sO.Mean() / k; q > 0.5 {
			t.Errorf("K = %g: without enzymes P/S is %g of K after a fortieth of the time", k, q)
		}
	}
}

// The mean of many boxes follows the rate equations when there are many molecules.
func TestSmooth(t *testing.T) {
	b := standard
	times := []float64{0, 20, 60, 120, 250}
	y, err := b.Smooth(times)
	if err != nil {
		t.Fatal(err)
	}
	at := make([]stat.Sample, len(times))
	for run := range 300 {
		c, err := b.Start(stat.Rand(3, uint64(run)))
		if err != nil {
			t.Fatal(err)
		}
		for i, n := range c.Sample(times) {
			at[i].Add(float64(n[P]))
		}
	}
	for i := 1; i < len(times); i++ {
		if d := math.Abs(at[i].Mean() - y[i][P]); d > 4*at[i].Err()+1 {
			t.Errorf("at %g s: %g +- %g molecules of product, the equations give %g", times[i], at[i].Mean(), at[i].Err(), y[i][P])
		}
	}
}

func TestBad(t *testing.T) {
	for _, b := range []Box{{}, {Enzymes: -1, Substrate: 1, On: 1, Off: 1, Cat: 1}, {Enzymes: 1, On: 1, Off: 1, Cat: 1}, {Enzymes: 1, Substrate: 1, Off: 1, Cat: 1},
		{Enzymes: 1, Substrate: 1, On: 1, Off: 1, Cat: math.Inf(1)}, {Enzymes: 1, Substrate: 1, On: 1, Off: 1, Cat: 1, K: -1}, {Enzymes: 1, Substrate: 1, On: 1, Off: 1, Cat: 1, K: 1, Alone: math.NaN()}} {
		if _, err := b.Start(stat.Rand(1, 1)); err == nil {
			t.Errorf("%+v: no error", b)
		}
	}
}
