package kin

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Counts is a small volume of a well-mixed solution with whole numbers of molecules. It follows the direct method of
// D. T. Gillespie: the time to the next event has an exponential law with the total rate, and the step of the event is
// chosen with a chance in proportion to its rate.
//
// Size is the number of molecules of one unit of concentration: for concentrations in mol/L it is the Avogadro constant
// times the volume in litres. The rate of a step in events per second is k Size times the product of
// n (n - 1) ... (n - N + 1) / Size^N, the number of ways to choose the molecules. For large n it is the rate of the
// smooth equations.
type Counts struct {
	Net  *Network
	Size float64
	N    []int
	T    float64
	Rand *rand.Rand

	change [][]int
	rates  []float64
	due    float64 // the time of the next event, when it is drawn and has not come yet
	drawn  bool
}

// NewCounts puts the counts n of the species in the volume at t = 0.
func NewCounts(w *Network, n []int, size float64, r *rand.Rand) (*Counts, error) {
	if len(n) != len(w.Species) {
		return nil, errors.New("kin: the start does not have one count for each species")
	}
	for _, v := range n {
		if v < 0 {
			return nil, errors.New("kin: a count is negative")
		}
	}
	if !(size > 0) || math.IsInf(size, 0) {
		return nil, errors.New("kin: the size of the volume is not positive")
	}
	return &Counts{Net: w, Size: size, N: append([]int(nil), n...), Rand: r, change: w.Change(), rates: make([]float64, len(w.Steps))}, nil
}

// Total computes the rates of all steps, in events per unit of time, and gives their sum.
func (c *Counts) Total() float64 {
	sum := 0.0
	for r, s := range c.Net.Steps {
		v := float64(s.K * c.Size)
		for _, p := range s.In {
			for i := range p.N {
				v = float64(v * float64(c.N[p.Species]-i) / c.Size)
			}
			if c.N[p.Species] < p.N {
				v = 0
			}
		}
		c.rates[r] = v
		sum += v
	}
	return sum
}

// Next makes the next event if it comes before the time end, and gives its step. When no event comes before end, the
// time goes to end and Next gives -1. An event that is drawn and comes after end waits for a later call, so the path of a
// run does not depend on the times at which it is read.
func (c *Counts) Next(end float64) int {
	sum := c.Total()
	if sum == 0 {
		c.T = end
		return -1
	}
	if !c.drawn {
		c.due, c.drawn = c.T+c.Rand.ExpFloat64()/sum, true
	}
	if c.due > end {
		c.T = end
		return -1
	}
	c.T, c.drawn = c.due, false
	u := float64(sum * c.Rand.Float64())
	r, last := 0, -1
	for ; r < len(c.rates); r++ {
		if c.rates[r] == 0 {
			continue
		}
		last = r
		if u < c.rates[r] {
			break
		}
		u -= c.rates[r]
	}
	for i, d := range c.change[last] {
		c.N[i] += d
	}
	return last
}

// Sample runs to each of the times, which must rise, and gives the counts there.
func (c *Counts) Sample(times []float64) [][]int {
	out := make([][]int, len(times))
	for i, t := range times {
		for c.Next(t) >= 0 {
		}
		out[i] = append([]int(nil), c.N...)
	}
	return out
}
