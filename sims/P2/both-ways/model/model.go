// Package model has a box of molecules that change from A to B and back, each one by chance. It has no fmt, so that a
// WebAssembly bundle can use it.
package model

import (
	"errors"
	"math"
	"math/rand/v2"

	"github.com/tamnd/chemistry3-handbook/sims/chem/kin"
)

// The species and the two steps of the box.
const (
	A, B              = 0, 1
	Forward, Backward = 0, 1
)

// Box is a number of molecules that are A or B. In a short time dt each A turns into B with the chance Kf dt, and each B
// turns into A with the chance Kb dt.
type Box struct {
	Kf, Kb float64 // 1/s
	A, B   int     // the molecules at the start
}

// Start gives a run of the box at t = 0.
func (b Box) Start(r *rand.Rand) (*kin.Counts, error) {
	if !(b.Kf >= 0) || !(b.Kb >= 0) || !(b.Kf+b.Kb > 0) || math.IsInf(b.Kf+b.Kb, 0) || b.A < 0 || b.B < 0 || b.A+b.B < 1 {
		return nil, errors.New("want rate constants of 0 or more, not both 0, and one molecule or more")
	}
	w := &kin.Network{Species: []string{"A", "B"}}
	if err := w.Add("A -> B", b.Kf); err != nil {
		return nil, err
	}
	if err := w.Add("B -> A", b.Kb); err != nil {
		return nil, err
	}
	return kin.NewCounts(w, []int{b.A, b.B}, 1, r)
}

// Chance gives the chance that a molecule is B at the time t, for one that is A at the start and for one that is B.
func (b Box) Chance(t float64) (fromA, fromB float64) {
	end := b.Kf / (b.Kf + b.Kb)
	left := math.Exp(-(b.Kf + b.Kb) * t)
	return end * (1 - left), end + float64((1-end)*left)
}

// Law gives the mean number of B at the time t and its variance. Each molecule goes its own way, so both groups follow the
// binomial law, and the sums of their means and of their variances are the answer.
func (b Box) Law(t float64) (mean, variance float64) {
	p, q := b.Chance(t)
	a, c := float64(b.A), float64(b.B)
	return a*p + c*q, float64(a*p*(1-p)) + float64(c*q*(1-q))
}
