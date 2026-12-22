// Package model has a box of single enzymes that bind, let go and convert their substrate at random. It has no fmt, so
// that a WebAssembly bundle can use it.
package model

import (
	"errors"
	"math"
	"math/rand/v2"

	"github.com/tamnd/chemistry3-handbook/sims/chem/kin"
)

// The species of the box.
const (
	S  = iota // free substrate
	P         // free product
	E         // free enzyme
	ES        // enzyme with a molecule in its pocket
)

// The steps. Unconvert and those after it are there only when the reaction can go back.
const (
	Bind = iota
	LetGo
	Convert
	Unconvert
	Alone
	AloneBack
)

// Box is a number of enzymes and of substrate molecules. In a short time dt a free enzyme meets each free substrate
// molecule with the chance On dt, a busy enzyme lets it go unchanged with the chance Off dt, and converts it with the
// chance Cat dt.
type Box struct {
	Enzymes, Substrate int
	On                 float64 // 1/s for each pair of an enzyme and a molecule
	Off, Cat           float64 // 1/s
	K                  float64 // when above 0, the reaction goes both ways, with P/S = K at rest
	Alone              float64 // 1/s, the chance that S becomes P without an enzyme, when K is above 0
}

// Back gives the chance for each pair that a free enzyme takes a molecule of product. It is not free to choose: at rest
// each step runs as often back as forward, so On Cat = K Off Back. With another value the enzyme would move the end of the
// reaction, and a box with and without it would be a machine that runs for ever.
func (b Box) Back() float64 {
	if b.K == 0 {
		return 0
	}
	return b.On * b.Cat / (b.Off * b.K)
}

// Half gives the constant of Michaelis in molecules: with so many free ones, half of the enzymes are busy.
func (b Box) Half() float64 { return (b.Off + b.Cat) / b.On }

// Law gives the rate of conversion of the saturation formula, in molecules per second, with s molecules of substrate.
func (b Box) Law(s float64) float64 { return b.Cat * float64(b.Enzymes) * s / (b.Half() + s) }

// Network gives the steps of the box.
func (b Box) Network() (*kin.Network, error) {
	for _, x := range []float64{b.On, b.Off, b.Cat} {
		if !(x > 0) || math.IsInf(x, 0) {
			return nil, errors.New("want three chances above 0")
		}
	}
	if b.Enzymes < 0 || b.Substrate < 1 || !(b.K >= 0) || math.IsInf(b.K, 0) || !(b.Alone >= 0) || math.IsInf(b.Alone, 0) {
		return nil, errors.New("want 0 enzymes or more, 1 molecule of substrate or more, and a K and a chance alone of 0 or more")
	}
	w := &kin.Network{Species: []string{"S", "P", "E", "ES"}}
	steps := []struct {
		step string
		k    float64
	}{{"E + S -> ES", b.On}, {"ES -> E + S", b.Off}, {"ES -> E + P", b.Cat}}
	if b.K > 0 {
		steps = append(steps, []struct {
			step string
			k    float64
		}{{"E + P -> ES", b.Back()}, {"S -> P", b.Alone}, {"P -> S", b.Alone / b.K}}...)
	}
	for _, x := range steps {
		if err := w.Add(x.step, x.k); err != nil {
			return nil, err
		}
	}
	return w, nil
}

// Start gives a run of the box at t = 0, with all enzymes free.
func (b Box) Start(r *rand.Rand) (*kin.Counts, error) {
	w, err := b.Network()
	if err != nil {
		return nil, err
	}
	return kin.NewCounts(w, []int{b.Substrate, 0, b.Enzymes, 0}, 1, r)
}

// Smooth gives the numbers of S, P, E and ES at the times by the rate equations, for a crowd without end.
func (b Box) Smooth(times []float64) ([][]float64, error) {
	w, err := b.Network()
	if err != nil {
		return nil, err
	}
	y, _, err := kin.Solve(w, []float64{float64(b.Substrate), 0, float64(b.Enzymes), 0}, times, kin.Options{})
	return y, err
}

// Rate counts conversions in one run. It first waits until the enzymes have filled up, eight times the time that this
// needs, and then counts for as long as the formula needs to convert the given part of the substrate.
func (b Box) Rate(part float64, r *rand.Rand) (perSecond float64, err error) {
	c, err := b.Start(r)
	if err != nil {
		return 0, err
	}
	s := float64(b.Substrate)
	wait := 8 / (b.On*s + b.Off + b.Cat)
	long := part * s / b.Law(s)
	for c.Next(wait) >= 0 {
	}
	n := 0
	for {
		step := c.Next(wait + long)
		if step < 0 {
			return float64(n) / long, nil
		}
		if step == Convert {
			n++
		}
	}
}
