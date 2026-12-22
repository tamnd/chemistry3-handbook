// Package kin has the kinetics of reaction networks with the law of mass action: the rate equations, a stiff solver
// for them, and the simulation of single molecules by the method of Gillespie. Each simulation of a chapter that
// follows a reaction in time uses it.
//
// The rate of a step is k times the product of the concentrations to the power of the coefficients on its left side.
// The rate counts events of the step, so for "2 A -> B" with the constant k
//
//	d[B]/dt = k [A]^2 and d[A]/dt = -2 k [A]^2.
//
// Some books write k for the loss of A, which is twice this k. Say which one a number of a paper is.
//
// The package has no fmt and no encoding/json, so that a WebAssembly bundle that uses it stays small.
package kin

import (
	"errors"
	"math"
	"strconv"
	"strings"
)

// Step is one elementary step: N molecules of each species on the left go in, N molecules of each on the right come out.
type Step struct {
	In, Out []Part
	K       float64
}

// Part is a species of a step, by its number in the network, with its coefficient.
type Part struct{ Species, N int }

// Network is a set of steps between species.
type Network struct {
	Species []string
	Steps   []Step
}

// Add adds a step written as "A + 2 B -> C" with the rate constant k. The names have no spaces and do not begin with a
// digit. "0" is an empty side: "0 -> A" is a constant supply and "A -> 0" is a loss. A new name gets the next number.
func (w *Network) Add(step string, k float64) error {
	left, right, ok := strings.Cut(step, "->")
	if !ok {
		return errors.New("kin: a step needs an arrow: " + step)
	}
	if !(k >= 0) || math.IsInf(k, 0) {
		return errors.New("kin: the rate constant is not a number from 0: " + step)
	}
	in, err := w.side(left)
	if err != nil {
		return err
	}
	out, err := w.side(right)
	if err != nil {
		return err
	}
	w.Steps = append(w.Steps, Step{in, out, k})
	return nil
}

func (w *Network) side(s string) ([]Part, error) {
	if strings.TrimSpace(s) == "0" {
		return nil, nil
	}
	var out []Part
	for _, term := range strings.Split(s, " + ") {
		f := strings.Fields(term)
		n := 1
		if len(f) == 2 {
			var err error
			if n, err = strconv.Atoi(f[0]); err != nil || n < 1 {
				return nil, errors.New("kin: bad coefficient in " + s)
			}
			f = f[1:]
		}
		if len(f) != 1 || f[0][0] >= '0' && f[0][0] <= '9' {
			return nil, errors.New("kin: bad term in " + s)
		}
		i := w.Index(f[0])
		if i < 0 {
			i = len(w.Species)
			w.Species = append(w.Species, f[0])
		}
		// The same species twice on a side is one part, so that A + A is 2 A.
		found := false
		for j := range out {
			if out[j].Species == i {
				out[j].N += n
				found = true
			}
		}
		if !found {
			out = append(out, Part{i, n})
		}
	}
	return out, nil
}

// Index is the number of a species, or -1.
func (w *Network) Index(name string) int {
	for i, s := range w.Species {
		if s == name {
			return i
		}
	}
	return -1
}

// Change gives the change of the count of each species in each step: Change()[r][i] for step r and species i.
func (w *Network) Change() [][]int {
	out := make([][]int, len(w.Steps))
	for r, s := range w.Steps {
		out[r] = make([]int, len(w.Species))
		for _, p := range s.In {
			out[r][p.Species] -= p.N
		}
		for _, p := range s.Out {
			out[r][p.Species] += p.N
		}
	}
	return out
}

// Rate is the rate of step r at the concentrations c.
func (w *Network) Rate(r int, c []float64) float64 {
	v := w.Steps[r].K
	for _, p := range w.Steps[r].In {
		v = float64(v * power(c[p.Species], p.N))
	}
	return v
}

func power(x float64, n int) float64 {
	v := 1.0
	for range n {
		v = float64(v * x)
	}
	return v
}

// Dim, F and Jac make a Network a System for Solve.
func (w *Network) Dim() int { return len(w.Species) }

// F writes the rate equations: dc[i]/dt is the sum over the steps of the change of i times the rate.
func (w *Network) F(_ float64, c, dc []float64) {
	clear(dc)
	for r, s := range w.Steps {
		v := w.Rate(r, c)
		for _, p := range s.In {
			dc[p.Species] -= float64(float64(p.N) * v)
		}
		for _, p := range s.Out {
			dc[p.Species] += float64(float64(p.N) * v)
		}
	}
}

// Jac writes J[i][j] = d(dc[i]/dt)/dc[j].
func (w *Network) Jac(_ float64, c []float64, J [][]float64) {
	for i := range J {
		clear(J[i])
	}
	for _, s := range w.Steps {
		for _, q := range s.In {
			d := float64(s.K * float64(q.N) * power(c[q.Species], q.N-1))
			for _, p := range s.In {
				if p != q {
					d = float64(d * power(c[p.Species], p.N))
				}
			}
			for _, p := range s.In {
				J[p.Species][q.Species] -= float64(float64(p.N) * d)
			}
			for _, p := range s.Out {
				J[p.Species][q.Species] += float64(float64(p.N) * d)
			}
		}
	}
}
