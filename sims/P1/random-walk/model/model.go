// Package model lets walkers take steps by coin, on a flat line and in a column where they are heavy. It has no fmt, so
// that a WebAssembly bundle can use it.
package model

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Walk is a crowd of walkers on a line. All start at 0. Each step has the length 1.
type Walk struct {
	Place []int
	Right float64 // the chance of a step to the right
	Steps int
	r     *rand.Rand
}

// NewWalk puts the walkers at 0.
func NewWalk(walkers int, right float64, r *rand.Rand) (*Walk, error) {
	if walkers < 1 || !(right >= 0 && right <= 1) {
		return nil, errors.New("want one walker or more, and a chance from 0 to 1")
	}
	return &Walk{Place: make([]int, walkers), Right: right, r: r}, nil
}

// Step throws one coin for each walker.
func (w *Walk) Step() {
	for i := range w.Place {
		if w.r.Float64() < w.Right {
			w.Place[i]++
		} else {
			w.Place[i]--
		}
	}
	w.Steps++
}

// Mean gives the mean of the places and the mean of their squares.
func (w *Walk) Mean() (place, square float64) {
	var a, b int
	for _, x := range w.Place {
		a += x
		b += x * x
	}
	n := float64(len(w.Place))
	return float64(a) / n, float64(b) / n
}

// Law gives what the mean place and the mean square go to for a crowd without end: n(2p - 1), and that squared plus
// 4np(1 - p). With a fair coin they are 0 and n.
func Law(steps int, right float64) (place, square float64) {
	n := float64(steps)
	place = n * (2*right - 1)
	return place, float64(place*place) + 4*n*right*(1-right)
}

// Chances gives the chance of each place from -steps to steps after so many steps: the binomial law. Each second one is 0.
func Chances(steps int, right float64) []float64 {
	p := make([]float64, 2*steps+1)
	all, _ := math.Lgamma(float64(steps + 1))
	for k := 0; k <= steps; k++ { // k steps to the right
		if right == 0 && k > 0 || right == 1 && k < steps {
			continue
		}
		a, _ := math.Lgamma(float64(k + 1))
		b, _ := math.Lgamma(float64(steps - k + 1))
		e := all - a - b
		if k > 0 {
			e += float64(k) * math.Log(right)
		}
		if k < steps {
			e += float64(steps-k) * math.Log(1-right)
		}
		p[2*k] = math.Exp(e)
	}
	return p
}

// Grain is a small ball in water.
type Grain struct {
	Radius float64 // m
	Excess float64 // how much denser it is than the water, kg/m^3
	T      float64 // K
}

const (
	boltzmann = 1.380649e-23 // J/K, exact in the SI
	gravity   = 9.80665      // m/s^2, the standard value
)

// Height is the height in m over which the number of grains falls by the factor e: kT/(m'g), where m' is the mass of the
// grain less that of the water it pushes aside.
func (g Grain) Height() float64 {
	return boltzmann * g.T / (4.0 / 3 * math.Pi * g.Radius * g.Radius * g.Radius * g.Excess * gravity)
}

// Column is a crowd of heavy walkers above a floor. Level 0 is the floor.
type Column struct {
	Level []int
	Up    float64 // the chance that a step up succeeds; a step down always does, except on the floor
	r     *rand.Rand
}

// NewColumn puts all the walkers on one level. The number of steps from one level to the next, in units of the height
// over which the crowd falls by e, is step.
func NewColumn(walkers, level int, step float64, r *rand.Rand) (*Column, error) {
	if walkers < 1 || level < 0 || !(step >= 0) {
		return nil, errors.New("want one walker or more, a level of 0 or more and a step of 0 or more")
	}
	c := &Column{Level: make([]int, walkers), Up: math.Exp(-step), r: r}
	for i := range c.Level {
		c.Level[i] = level
	}
	return c, nil
}

// Step throws a fair coin for each walker: up or down by one level. Up costs energy, so only the part exp(-mgh/kT) of the
// steps up succeeds, and a walker on the floor cannot go down. At rest the steps up from each level are as many as the
// steps down to it, and then the crowd thins by the factor Up from one level to the next, exactly.
func (c *Column) Step() {
	for i, l := range c.Level {
		if c.r.Uint64()&1 == 0 {
			if l > 0 {
				c.Level[i]--
			}
		} else if c.r.Float64() < c.Up {
			c.Level[i]++
		}
	}
}

// Count gives the number of walkers on each level.
func (c *Column) Count() []int {
	var n []int
	for _, l := range c.Level {
		for l >= len(n) {
			n = append(n, 0)
		}
		n[l]++
	}
	return n
}

// Half estimates how many levels the crowd needs to become half as dense, and the standard error. For the law of the
// column the mean level m says all: the factor from level to level is m/(m + 1). The relative error is about 1/sqrt(N).
func (c *Column) Half() (levels, err float64) {
	sum := 0
	for _, l := range c.Level {
		sum += l
	}
	m := float64(sum) / float64(len(c.Level))
	if m == 0 {
		return 0, 0
	}
	levels = math.Ln2 / math.Log(1+1/m)
	// d levels/d m = levels^2/(ln 2 m (m + 1)), and the variance of a level is m (m + 1).
	err = levels * levels / math.Ln2 / math.Sqrt(m*(m+1)*float64(len(c.Level)))
	return
}
