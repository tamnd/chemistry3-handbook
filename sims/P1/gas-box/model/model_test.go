package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/discs"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// crowd is a gas in a box 60 nm long, at a pressure of the law of 1 bar at 300 K.
func crowd(n int, radius, T float64) Gas {
	const l = 60
	return Gas{N: n, L: l, H: float64(n) * discs.R * 300 * Bar / Depth / l, Radius: radius, Mass: Mass, T: T}
}

func read(t *testing.T, g Gas, ps float64, run uint64) Reading {
	t.Helper()
	r, err := g.Read(ps, 1662, run)
	if err != nil {
		t.Fatal(err)
	}
	return r
}

// The hits give the law pV = N k_B T within 1 percent when the discs cover less than 0.1 percent of the box, at three
// temperatures and three volumes. Nobody writes the law into the motion.
func TestLaw(t *testing.T) {
	t.Parallel()
	for i, c := range []struct{ T, stretch float64 }{{300, 1}, {600, 1}, {200, 1}, {300, 0.7}, {300, 2}} {
		g := crowd(400, 0.05, c.T)
		g.L *= c.stretch
		if g.Cover() > 0.001 {
			t.Fatalf("the cover is %g", g.Cover())
		}
		r := read(t, g, 50000, uint64(i))
		if math.Abs(r.Ratio-1) > 0.01 || r.ErrRa > 0.006 {
			t.Errorf("%g K, %g nm: %.4f +- %.4f of the law", g.T, g.L, r.Ratio, r.ErrRa)
		}
	}
}

// Larger discs press more than the law says, as the theory of hard discs says.
func TestSize(t *testing.T) {
	t.Parallel()
	for i, radius := range []float64{0.05, 0.4, 0.8} {
		g := crowd(400, radius, 300)
		r := read(t, g, 20000, uint64(10+i))
		if want := g.Size(); math.Abs(r.Ratio-want) > 4*r.ErrRa+0.02*(want-1) {
			t.Errorf("radius %g nm, cover %.3f: %.4f +- %.4f of the law, want %.4f", radius, g.Cover(), r.Ratio, r.ErrRa, want)
		}
	}
}

// The number of hits and the mean push are those of the theory for a gas in space. At one pressure a gas that is twice as
// hot has 1/sqrt(2) of the hits, and each is sqrt(2) as strong.
func TestHits(t *testing.T) {
	t.Parallel()
	cold, hot := crowd(400, 0.05, 300), crowd(400, 0.05, 600)
	hot.L *= 2
	a, b := read(t, cold, 50000, 20), read(t, hot, 100000, 21)
	for _, c := range []struct {
		g Gas
		r Reading
	}{{cold, a}, {hot, b}} {
		if d := c.r.Rate/c.g.HitRate() - 1; math.Abs(d) > 0.02 {
			t.Errorf("%g K: %.4f hits in 1 ps, want %.4f", c.g.T, c.r.Rate, c.g.HitRate())
		}
		if d := c.r.Push/c.g.MeanPush() - 1; math.Abs(d) > 0.01 {
			t.Errorf("%g K: the mean push is %.4f, want %.4f", c.g.T, c.r.Push, c.g.MeanPush())
		}
	}
	if d := b.Rate/a.Rate*math.Sqrt2 - 1; math.Abs(d) > 0.02 {
		t.Errorf("at one pressure the hot gas has %.4f of the hits", b.Rate/a.Rate)
	}
	if d := b.Push/a.Push/math.Sqrt2 - 1; math.Abs(d) > 0.01 {
		t.Errorf("at one pressure a hit of the hot gas is %.4f as strong", b.Push/a.Push)
	}
}

// The speeds meet the law of Maxwell and Boltzmann in two dimensions, and so do the energies.
func TestSpeeds(t *testing.T) {
	t.Parallel()
	g := crowd(1000, Radius, 300)
	b, err := g.Box(1662, 30)
	if err != nil {
		t.Fatal(err)
	}
	const bins, step, looks = 32, 0.05, 40
	got, want := make([]int, bins), make([]float64, bins)
	over := 0
	for range looks {
		for _, v := range b.Speeds() {
			got[min(bins-1, int(v/step))]++
			if g.Mass*v*v/2 > 5 {
				over++
			}
		}
		b.Warm(10)
	}
	const all = 1000 * looks
	for k := range want {
		p := Faster(step*float64(k), g.Mass, g.T)
		if k < bins-1 {
			p -= Faster(step*float64(k+1), g.Mass, g.T)
		}
		want[k] = p * all
	}
	chi2, groups := stat.ChiSquare(got, want)
	if f := float64(groups - 1); math.Abs(chi2-f) > 4*math.Sqrt(2*f) {
		t.Errorf("chi^2 is %.1f for %g degrees of freedom", chi2, f)
	}
	p := Above(5, g.T)
	if part, e := float64(over)/all, math.Sqrt(p*(1-p)/all); math.Abs(part-p) > 4*e {
		t.Errorf("the part with more than 5 kJ/mol is %.4f, want %.4f +- %.4f", part, p, e)
	}
}

func TestArguments(t *testing.T) {
	g := crowd(100, Radius, 300)
	for _, ps := range []float64{0, -1, math.Inf(1), math.NaN()} {
		if _, err := g.Read(ps, 1, 1); err == nil {
			t.Errorf("%g ps: no error", ps)
		}
	}
	g.T = 0
	if _, err := g.Read(10, 1, 1); err == nil {
		t.Error("0 K: no error")
	}
}
