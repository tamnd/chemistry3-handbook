// Package model counts the hits of a crowd of molecules on the walls of a box. The command sims/P1/gas-box
// runs it. The motion is that of sims/chem/discs, in a box with four smooth walls.
//
// The box is a thin slice of a gas, Depth deep, and the molecules move in its plane only. The push on a wall needs only the
// motion at right angles to that wall, and this motion is the same in a slice and in a gas in space: the hits, their pushes
// and the pressure agree with a gas in space. The speeds do not, because a disc has two directions of motion and a molecule
// in space has three.
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/discs"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The gas of the figures. The mass is that of a nitrogen molecule. The radius is made up and less than that of a molecule,
// so that the crowd is close to the ideal gas.
const (
	Radius = 0.1    // nm
	Mass   = 28.014 // u
	Depth  = 3.45   // nm: near the mean distance of the molecules of a gas at 1 bar and 300 K
)

// Bar is the pressure 1 u/(nm ps^2) in bar.
const Bar = 1e5 / 6.02214076e3

// Gas is the crowd to run.
type Gas struct {
	N            int
	L, H         float64 // the length and the height of the box, nm
	Radius, Mass float64 // nm, u
	T            float64 // K
}

// Box puts the discs in the box and lets each hit others 20 times.
func (g Gas) Box(seed, run uint64) (*discs.Box, error) {
	b, err := discs.NewWalls(g.N, g.L, g.H, g.Radius, g.Mass, g.T, seed, run)
	if err != nil {
		return nil, err
	}
	b.Warm(20)
	return b, nil
}

// Law is the pressure of the law pV = N k_B T, in bar.
func (g Gas) Law() float64 { return float64(g.N) * discs.R * g.T / (g.L * g.H * Depth) * Bar }

// Cover is the part of the area of the box under the discs.
func (g Gas) Cover() float64 { return float64(g.N) * math.Pi * g.Radius * g.Radius / (g.L * g.H) }

// Size is the factor by which the size of the discs raises the pressure on a wall above the law. The crowd presses more
// because the discs keep each other away, (1 + c^2/8)/(1 - c)^2 for the cover c (Henderson 1975, doi
// 10.1080/00268977500102511), and because a centre stays one radius away from each wall, L/(L - 2r).
func (g Gas) Size() float64 {
	c := g.Cover()
	return (1 + c*c/8) / ((1 - c) * (1 - c)) * g.L / (g.L - 2*g.Radius)
}

// HitRate is the number of hits on the wall on the right in 1 ps for points: (n/4) times the mean speed in space times the
// area of the wall, which is N/L sqrt(RT/(2 pi m)).
func (g Gas) HitRate() float64 {
	return float64(g.N) / g.L * math.Sqrt(discs.R*g.T/(2*math.Pi*g.Mass))
}

// MeanPush is the mean of the push of one hit for points, sqrt(2 pi m R T), in u nm/ps.
func (g Gas) MeanPush() float64 { return math.Sqrt(2 * math.Pi * g.Mass * discs.R * g.T) }

// Hit is a hit on the wall on the right: the time in ps and the push in u nm/ps.
type Hit struct{ At, Push float64 }

// Hits runs the box up to the time end and gives the hits on the wall on the right.
func Hits(b *discs.Box, end float64) []Hit {
	var out []Hit
	for {
		h, ok := b.Next(end)
		if !ok {
			return out
		}
		if h.J == discs.Right {
			out = append(out, Hit{b.Now, h.Push})
		}
	}
}

// Reading is what the wall on the right counts in the time Time, with standard errors from ten equal parts of the time.
type Reading struct {
	Time         float64 // ps
	Hits         int
	Rate, ErrR   float64 // hits in 1 ps
	Push, ErrP   float64 // the mean push of one hit, u nm/ps
	Bar, ErrBar  float64 // the pressure, bar
	Ratio, ErrRa float64 // the pressure over that of the law
}

var errArgs = errors.New("bad arguments")

// Read runs the gas for the time ps and reads the wall on the right.
func (g Gas) Read(ps float64, seed, run uint64) (Reading, error) {
	const parts = 10
	if !(ps > 0) || math.IsInf(ps, 0) {
		return Reading{}, errArgs
	}
	b, err := g.Box(seed, run)
	if err != nil {
		return Reading{}, err
	}
	var rate, push, bar stat.Sample
	r := Reading{Time: ps}
	for k := range parts {
		hits := Hits(b, ps*float64(k+1)/parts)
		sum := 0.0
		for _, h := range hits {
			sum += h.Push
		}
		r.Hits += len(hits)
		rate.Add(float64(len(hits)) * parts / ps)
		if len(hits) > 0 {
			push.Add(sum / float64(len(hits)))
		}
		bar.Add(sum * parts / ps / (g.H * Depth) * Bar)
	}
	r.Rate, r.ErrR, r.Push, r.ErrP = rate.Mean(), rate.Err(), push.Mean(), push.Err()
	r.Bar, r.ErrBar = bar.Mean(), bar.Err()
	r.Ratio, r.ErrRa = r.Bar/g.Law(), r.ErrBar/g.Law()
	return r, nil
}

// Faster is the part of a large crowd of discs with a speed above v (nm/ps): exp(-m v^2/2RT), the law of Maxwell and
// Boltzmann in two dimensions.
func Faster(v, mass, T float64) float64 { return math.Exp(-mass * v * v / (2 * discs.R * T)) }

// Above is the part of a large crowd of discs with an energy of motion above e (kJ/mol): exp(-e/RT).
func Above(e, T float64) float64 { return math.Exp(-e / (discs.R * T)) }
