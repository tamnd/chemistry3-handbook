// Package model has two solids that share a fixed number of energy packets (P2, Chapter 4). Each solid has a number of
// places, and a place holds any whole number of packets. A step takes two places at random, one after the other, and
// moves one packet from the first to the second if the first has one. The step from one arrangement to another and the
// step back have the same chance, 1/(places)^2, so in the long run each arrangement comes equally often. No step knows
// which solid has more.
package model

import (
	"errors"
	"math"
	"math/rand/v2"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// Blocks are the places of the two solids and the packets that they hold: N[0..A-1] is solid A, the rest solid B.
type Blocks struct {
	A  int   // places of solid A
	N  []int // packets at each place
	QA int   // packets in solid A
	Q  int   // packets in both, which never changes
	r  *rand.Rand
}

// New puts qa packets into solid A and qb into solid B, each packet at a random place of its solid.
func New(a, b, qa, qb int, seed, run uint64) (*Blocks, error) {
	if a < 1 || b < 1 || qa < 0 || qb < 0 {
		return nil, errors.New("two-blocks: want a place or more in each solid, and no number of packets below 0")
	}
	s := &Blocks{A: a, N: make([]int, a+b), QA: qa, Q: qa + qb, r: stat.Rand(seed, run)}
	for range qa {
		s.N[s.r.IntN(a)]++
	}
	for range qb {
		s.N[a+s.r.IntN(b)]++
	}
	return s, nil
}

// Step is one try to move a packet from place i to place j.
func (s *Blocks) Step() {
	i, j := s.r.IntN(len(s.N)), s.r.IntN(len(s.N))
	if s.N[i] == 0 {
		return
	}
	s.N[i]--
	s.N[j]++
	if i < s.A {
		s.QA--
	}
	if j < s.A {
		s.QA++
	}
}

// Run makes n steps.
func (s *Blocks) Run(n int) {
	for range n {
		s.Step()
	}
}

// LnWays is ln W for q packets on n places: W = (q+n-1)!/(q! (n-1)!).
func LnWays(n, q int) float64 {
	g := func(x int) float64 { v, _ := math.Lgamma(float64(x)); return v }
	return g(q+n) - g(q+1) - g(n)
}

// Shares gives, for each number k of packets in solid A from 0 to q, the part of all arrangements of q packets on a + b
// places that have it.
func Shares(a, b, q int) []float64 {
	out := make([]float64, q+1)
	all := LnWays(a+b, q)
	for k := range out {
		out[k] = math.Exp(LnWays(a, k) + LnWays(b, q-k) - all)
	}
	return out
}
