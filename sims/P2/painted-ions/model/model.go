// Package model plays the exchange of ions between a full solution and the outer layer of a crystal, ion by ion. Some of
// the ions are painted. README.md has the rules and the exact law.
package model

import (
	"errors"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// Most is the largest number of ions in the water or in the layer.
const Most = 100000

var errBad = errors.New("want 1 to 100000 ions in the water and in the layer, no more painted ones than ions in the water, and no more to swap than ions on either side")

// Border is a crystal in its full solution. In each minute Swap ions leave the layer and as many come to it, so the two
// numbers stay.
type Border struct {
	Water, Layer int // the ions on each side
	Painted      int // how many are painted; at the start all of them are in the water
	Swap         int // the ions that go each way in a minute
}

func (b Border) Check() error {
	if b.Water < 1 || b.Water > Most || b.Layer < 1 || b.Layer > Most || b.Painted < 0 || b.Painted > b.Water ||
		b.Swap < 0 || b.Swap > min(b.Water, b.Layer) {
		return errBad
	}
	return nil
}

// Game is one run. An ion is its number: the ions in the water at the start come first, and of these the painted ones.
type Game struct {
	Border
	Side   []int  // the ion at each place: first the places in the water, then those in the layer
	Minute int    // the minutes played
	Stayed int    // the ions that have been in the water all the time
	Fresh  []bool // the places whose ion came in the last minute
	left   []bool // the ions that have left the water at least once
	wet    []int  // the places in the water, in an order that changes
	dry    []int
	draw   func(n int) int
}

// New starts a run. The same seed and run give the same game.
func New(b Border, seed, run uint64) (*Game, error) {
	if err := b.Check(); err != nil {
		return nil, err
	}
	n := b.Water + b.Layer
	g := &Game{Border: b, Side: make([]int, n), Stayed: b.Water, Fresh: make([]bool, n), left: make([]bool, b.Water),
		wet: make([]int, b.Water), dry: make([]int, b.Layer), draw: stat.Rand(seed, run).IntN}
	for i := range g.Side {
		g.Side[i] = i
	}
	for i := range g.wet {
		g.wet[i] = i
	}
	for i := range g.dry {
		g.dry[i] = b.Water + i
	}
	return g, nil
}

// Step plays one minute: Swap ions of the water and Swap ions of the layer, all taken at random, change places.
func (g *Game) Step() {
	g.Minute++
	clear(g.Fresh)
	pick := func(places []int, i int) int { // the places before i are taken already
		j := i + g.draw(len(places)-i)
		places[i], places[j] = places[j], places[i]
		return places[i]
	}
	for i := range g.Swap {
		w, d := pick(g.wet, i), pick(g.dry, i)
		if ion := g.Side[w]; ion < g.Water && !g.left[ion] {
			g.left[ion] = true
			g.Stayed--
		}
		g.Side[w], g.Side[d] = g.Side[d], g.Side[w]
		g.Fresh[w], g.Fresh[d] = true, true
	}
}

// IsPainted says whether the ion at a place is painted.
func (g *Game) IsPainted(place int) bool { return g.Side[place] < g.Painted }

// HasStayed says whether the ion at a place has been in the water all the time.
func (g *Game) HasStayed(place int) bool { return g.Side[place] < g.Water && !g.left[g.Side[place]] }

// Wet counts the painted ions in the water.
func (g *Game) Wet() int {
	n := 0
	for i := range g.Water {
		if g.IsPainted(i) {
			n++
		}
	}
	return n
}

// Moment is what the exact law says about the painted ions in the water: the mean of many games and their variance.
type Moment struct{ Mean, Var float64 }

// Law gives the mean and the variance after 0, 1, ... minutes. In one minute the ions that go are taken without putting
// back, so the painted ones among them have the hypergeometric law, on both sides.
func (b Border) Law(minutes int) ([]Moment, error) {
	if err := b.Check(); err != nil {
		return nil, err
	}
	if minutes < 0 || minutes > Most {
		return nil, errBad
	}
	W, L, M, s := float64(b.Water), float64(b.Layer), float64(b.Painted), float64(b.Swap)
	// With m painted in the water, s m/W of them go on average, with the variance s m(W - m)/W^2 (W - s)/(W - 1).
	part := func(n float64) float64 {
		if n < 2 {
			return 0
		}
		return s / (n * n) * (n - s) / (n - 1)
	}
	keep := 1 - s/W - s/L
	out := make([]Moment, minutes+1)
	out[0] = Moment{Mean: M}
	for i := range minutes {
		m, v := out[i].Mean, out[i].Var
		two := v + m*m // the mean of m^2
		out[i+1] = Moment{
			Mean: keep*m + s*M/L,
			Var:  keep*keep*v + part(W)*(m*W-two) + part(L)*((M-m)*L-(M*M-2*M*m+two)),
		}
	}
	return out, nil
}

// End gives the mean and the variance after a very long time: each arrangement of the ions is then as likely as any other.
func (b Border) End() Moment {
	W, M, n := float64(b.Water), float64(b.Painted), float64(b.Water+b.Layer)
	return Moment{Mean: M * W / n, Var: W * M / n * (1 - M/n) * (n - W) / (n - 1)}
}

// LayerFrom gives the number of ions in the layer from the painted ones that are still in the water at the end, as Paneth
// did it: the marks are then spread evenly, so the ratio of the ions is that of the marks. It gives 0 when no mark is left.
func (b Border) LayerFrom(wet float64) float64 {
	if !(wet > 0) {
		return 0
	}
	return float64(b.Water) * (float64(b.Painted) - wet) / wet
}
