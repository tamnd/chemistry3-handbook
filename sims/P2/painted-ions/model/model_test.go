package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

var section = Border{Water: 100, Layer: 300, Painted: 100, Swap: 10}

// The mean of the section: 25 + 75 (1 - 1/10 - 1/30)^k, which figs/P2/p2-10-tagged-crystal.py draws.
func TestMean(t *testing.T) {
	law, err := section.Law(40)
	if err != nil {
		t.Fatal(err)
	}
	for k, m := range law {
		if want := 25 + 75*math.Pow(1-0.1-1./30, float64(k)); math.Abs(m.Mean-want) > 1e-10 {
			t.Errorf("minute %d: %.12f, want %.12f", k, m.Mean, want)
		}
	}
}

// The law of the whole count, minute by minute, for a small border: a sum over all ways to take the ions. Its mean and
// variance are those of Law, and after many minutes it is the hypergeometric law, with the mean and variance of End.
func TestWholeLaw(t *testing.T) {
	choose := func(n, k int) float64 {
		if k < 0 || k > n {
			return 0
		}
		c := 1.0
		for i := range k {
			c *= float64(n-i) / float64(i+1)
		}
		return c
	}
	for _, b := range []Border{{4, 6, 3, 2}, {5, 3, 5, 3}, {1, 9, 1, 1}, {8, 8, 0, 4}, {7, 12, 6, 0}} {
		law, err := b.Law(200)
		if err != nil {
			t.Fatal(err)
		}
		take := func(n, m, k int) float64 { // k painted ones among Swap of n places with m painted
			return choose(m, k) * choose(n-m, b.Swap-k) / choose(n, b.Swap)
		}
		p := make([]float64, b.Painted+1)
		p[b.Painted] = 1
		for minute := range law {
			mean, two := 0.0, 0.0
			for m, x := range p {
				mean += x * float64(m)
				two += x * float64(m*m)
			}
			if d := math.Abs(mean - law[minute].Mean); d > 1e-10 {
				t.Fatalf("%+v, minute %d: the mean is %g away", b, minute, d)
			}
			if d := math.Abs(two - mean*mean - law[minute].Var); d > 1e-10 {
				t.Fatalf("%+v, minute %d: the variance is %g away", b, minute, d)
			}
			next := make([]float64, len(p))
			for m, x := range p {
				if x == 0 {
					continue
				}
				for out := 0; out <= min(m, b.Swap); out++ {
					for in := 0; in <= min(b.Painted-m, b.Swap); in++ {
						next[m-out+in] += x * take(b.Water, m, out) * take(b.Layer, b.Painted-m, in)
					}
				}
			}
			p = next
		}
		if b.Swap == 0 || b.Swap == b.Water {
			continue // nothing moves, or all of one side goes in one step
		}
		for m, x := range p {
			want := choose(b.Water, m) * choose(b.Layer, b.Painted-m) / choose(b.Water+b.Layer, b.Painted)
			if math.Abs(x-want) > 1e-9 {
				t.Errorf("%+v: at the end %d painted ions with the chance %g, want %g", b, m, x, want)
			}
		}
		if e := b.End(); math.Abs(e.Mean-law[200].Mean) > 1e-9 || math.Abs(e.Var-law[200].Var) > 1e-9 {
			t.Errorf("%+v: the end is %+v, want %+v", b, law[200], e)
		}
	}
}

// 4000 games against the law: the mean within four standard errors, the variance within four of its own, and at the end
// the ions that never left the water against 100 (9/10)^k.
func TestGames(t *testing.T) {
	const games = 4000
	law, err := section.Law(40)
	if err != nil {
		t.Fatal(err)
	}
	counts := make([]stat.Sample, 41)
	var stayed stat.Sample
	for run := range games {
		g, err := New(section, 1913, uint64(run))
		if err != nil {
			t.Fatal(err)
		}
		counts[0].Add(float64(g.Wet()))
		for g.Minute < 40 {
			g.Step()
			counts[g.Minute].Add(float64(g.Wet()))
		}
		stayed.Add(float64(g.Stayed))
	}
	for k := 1; k <= 40; k++ {
		c := counts[k]
		if d := math.Abs(c.Mean() - law[k].Mean); d > 4*c.Err() {
			t.Errorf("minute %d: mean %.3f, want %.3f +- %.3f", k, c.Mean(), law[k].Mean, c.Err())
		}
		if d := math.Abs(c.Var()/law[k].Var - 1); d > 4*math.Sqrt(2./(games-1)) {
			t.Errorf("minute %d: variance %.3f, want %.3f", k, c.Var(), law[k].Var)
		}
	}
	if want := 100 * math.Pow(0.9, 40); math.Abs(stayed.Mean()-want) > 4*stayed.Err() {
		t.Errorf("%.3f ions never left the water, want %.3f +- %.3f", stayed.Mean(), want, stayed.Err())
	}
}

// No ion is lost or made in a game, and its counts agree with a count of all the places.
func TestKeep(t *testing.T) {
	b := Border{Water: 40, Layer: 90, Painted: 25, Swap: 7}
	g, err := New(b, 1, 1)
	if err != nil {
		t.Fatal(err)
	}
	gone := map[int]bool{}
	for range 100 {
		before := append([]int(nil), g.Side...)
		g.Step()
		seen := make([]bool, 130)
		moved, painted, stayed := 0, 0, 0
		for i, ion := range g.Side {
			if seen[ion] {
				t.Fatalf("minute %d: ion %d is in two places", g.Minute, ion)
			}
			seen[ion] = true
			if ion != before[i] {
				moved++
				if !g.Fresh[i] {
					t.Fatalf("minute %d: place %d has a new ion and is not fresh", g.Minute, i)
				}
			}
			if i >= b.Water && ion < b.Water {
				gone[ion] = true
			}
			if g.IsPainted(i) {
				painted++
			}
		}
		for i := range g.Side {
			if g.HasStayed(i) {
				stayed++
			}
		}
		if moved != 2*b.Swap || painted != b.Painted || stayed != b.Water-len(gone) || stayed != g.Stayed {
			t.Fatalf("minute %d: %d moved, %d painted, %d stayed (%d by the game, want %d)", g.Minute, moved, painted, stayed, g.Stayed, b.Water-len(gone))
		}
	}
}

func TestLayerFrom(t *testing.T) {
	if got := section.LayerFrom(section.End().Mean); math.Abs(got-300) > 1e-9 {
		t.Errorf("the layer has %g ions, want 300", got)
	}
	if got := section.LayerFrom(0); got != 0 {
		t.Errorf("no mark in the water gives a layer of %g", got)
	}
}

func TestRefuses(t *testing.T) {
	for _, b := range []Border{{0, 1, 0, 0}, {1, 0, 0, 0}, {5, 5, 6, 1}, {5, 5, -1, 1}, {5, 9, 1, 6}, {9, 5, 1, 6}, {5, 5, 1, -1}, {Most + 1, 5, 1, 1}} {
		if _, err := New(b, 1, 1); err == nil {
			t.Errorf("%+v: no error", b)
		}
		if _, err := b.Law(5); err == nil {
			t.Errorf("%+v: no error from the law", b)
		}
	}
	if _, err := section.Law(-1); err == nil {
		t.Error("a law for less than no time")
	}
}
