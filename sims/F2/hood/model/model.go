// Package model follows the molecules of a vapour in a ventilated box after the last drop has evaporated. The box can have
// a slow corner. It gives the exact mean to compare with. README.md has the equations and the limits. The program gives
// no advice for a real spill.
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The most molecules in a run.
const MostMolecules = 1000000

var errBad = errors.New("want 0.1 to 1000 air changes in an hour, a corner from 0 to 0.9 of the box, a corner that changes its air 0.001 to 1000 times in an hour, and 1 to 1000000 molecules")

// Box is a ventilated box. Changes is the fresh air of an hour, in volumes of the box. Corner is the part of the box where
// the air hardly moves, and Slow says how many times in an hour that corner changes its own air with the rest. The fan
// draws from the rest only.
type Box struct {
	Changes, Corner, Slow float64
}

func (b Box) check() error {
	if !(b.Changes >= 0.1 && b.Changes <= 1000) || !(b.Corner >= 0 && b.Corner <= 0.9) || !(b.Slow >= 0.001 && b.Slow <= 1000) {
		return errBad
	}
	return nil
}

// Escape gives for each molecule the time in hours when it leaves the box. At the start the vapour is spread evenly.
func (b Box) Escape(molecules int, seed uint64) ([]float64, error) {
	if err := b.check(); err != nil {
		return nil, err
	}
	if molecules < 1 || molecules > MostMolecules {
		return nil, errBad
	}
	r := stat.Rand(seed, 0)
	out := b.Changes / (1 - b.Corner)        // from the rest to the fan, 1/h
	in := b.Slow * b.Corner / (1 - b.Corner) // from the rest into the corner, 1/h
	ts := make([]float64, molecules)
	for i := range ts {
		t := 0.0
		hidden := r.Float64() < b.Corner
		for {
			if hidden {
				t += r.ExpFloat64() / b.Slow
				hidden = false
			}
			t += r.ExpFloat64() / (out + in)
			if r.Float64()*(out+in) < out {
				break
			}
			hidden = true
		}
		ts[i] = t
	}
	return ts, nil
}

// Left gives after t hours the part of the vapour that is still in the box, and the concentration in the corner as a part
// of the first concentration. Without a corner the first is exp(-A t).
func (b Box) Left(t float64) (left, corner float64) {
	if b.Corner == 0 {
		x := math.Exp(-b.Changes * t)
		return x, x
	}
	// x is the concentration in the rest and y the one in the corner:
	// x' = -(out + in) x + in y, and y' = slow (x - y). Two rates solve it.
	out, in := b.Changes/(1-b.Corner), b.Slow*b.Corner/(1-b.Corner)
	a, d := out+in, b.Slow
	half, root := (a+d)/2, math.Sqrt((a-d)*(a-d)/4+in*d)
	fast := half + root
	slow := out * d / fast
	// Start at x = y = 1, so y'(0) = 0 and x'(0) = -out.
	ef, es := math.Exp(-fast*t), math.Exp(-slow*t)
	x := ((out-slow)*ef + (fast-out)*es) / (fast - slow)
	y := (fast*es - slow*ef) / (fast - slow)
	return (1-b.Corner)*x + b.Corner*y, y
}

// Until gives the time in hours after which the part p of the vapour is left, for 0 < p < 1.
func (b Box) Until(p float64) float64 {
	low, high := 0.0, 1/b.Changes
	for left, _ := b.Left(high); left > p; left, _ = b.Left(high) {
		low, high = high, 2*high
	}
	for range 100 {
		mid := (low + high) / 2
		if left, _ := b.Left(mid); left > p {
			low = mid
		} else {
			high = mid
		}
	}
	return (low + high) / 2
}
