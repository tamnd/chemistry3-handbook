// Package model is a crowd of hard discs in a box that react when they meet with enough energy. The motion is that of
// sims/chem/discs, in a box that wraps around. The command sims/P2/collide and the WebAssembly bundle of P2 run it.
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/discs"
)

// R is the gas constant in kJ/(mol K).
const R = discs.R

var errArgs = errors.New("bad arguments")

// The values of a made-up gas: discs of the size of a small molecule, with the mass of one, and a barrier that a few
// percent of the hits pass at room temperature.
const (
	Radius = 0.2  // nm
	Mass   = 45.0 // u, or g/mol
	Ea     = 10.0 // kJ/mol
)

// Kind is the substance of a disc.
type Kind uint8

// The reaction is A + B -> C + D. The products and the substance S do not react. All the discs have one size and one
// mass, and the reaction gives no heat, so the crowd stays at one temperature.
const (
	A Kind = iota
	B
	C
	D
	S
	kinds
)

// Crowd is a box of discs that react.
type Crowd struct {
	*discs.Box
	Kind    []Kind
	Count   [kinds]int
	Barrier float64 // kJ/mol: an A and a B that meet with this energy along the line of centres react
	Refill  bool    // the discs that react stay A and B, as if new ones came in at once, so [A] and [B] do not change

	Hits      int     // all the collisions
	Meetings  int     // the collisions of an A with a B
	Reactions int     // the meetings with enough energy
	Pairs     float64 // the sum of A x B x time, in ps, up to Now
}

// NewCrowd puts nA discs of A, nB of B and nS of S in a box and warms it.
func NewCrowd(nA, nB, nS int, side, radius, mass, T, barrier float64, seed, run uint64) (*Crowd, error) {
	if nA < 0 || nB < 0 || nS < 0 || !(barrier >= 0) {
		return nil, errArgs
	}
	b, err := discs.New(nA+nB+nS, side, radius, mass, T, seed, run)
	if err != nil {
		return nil, err
	}
	b.Warm(20)
	c := &Crowd{Box: b, Kind: make([]Kind, b.N), Barrier: barrier}
	for i := range c.Kind {
		switch {
		case i < nA:
			c.Kind[i] = A
		case i < nA+nB:
			c.Kind[i] = B
		default:
			c.Kind[i] = S
		}
		c.Count[c.Kind[i]]++
	}
	return c, nil
}

// Run follows the crowd up to the time end, in ps. A meeting of A and B with enough energy makes C and D.
func (c *Crowd) Run(end float64) {
	for {
		from := c.Now
		h, ok := c.Next(end)
		c.Pairs += float64(float64(c.Count[A]*c.Count[B]) * (c.Now - from))
		if !ok {
			return
		}
		c.Hits++
		i, j := h.I, h.J
		if c.Kind[i] == B {
			i, j = j, i
		}
		if c.Kind[i] != A || c.Kind[j] != B {
			continue
		}
		c.Meetings++
		if h.Energy >= c.Barrier {
			c.Reactions++
			if c.Refill {
				continue
			}
			c.Kind[i], c.Kind[j] = C, D
			c.Count[A]--
			c.Count[B]--
			c.Count[C]++
			c.Count[D]++
		}
	}
}

// K is the rate constant that the crowd shows, in nm^2/ps: the reactions for each time and area, divided by the numbers
// of A and of B for each area. Its error is the counting error. With no reaction yet, both are 0.
func (c *Crowd) K() (k, err float64) {
	if c.Reactions == 0 {
		return 0, 0
	}
	k = float64(c.Reactions) * c.L * c.L / c.Pairs
	return k, k / math.Sqrt(float64(c.Reactions))
}

// Mix is a crowd to measure: the numbers of A, B and S, the part of the area that they cover, and the conditions.
type Mix struct {
	A, B, S      int
	Phi          float64
	T, Barrier   float64
	Radius, Mass float64
}

// Side is the side of the box in nm.
func (m Mix) Side() float64 {
	return m.Radius * math.Sqrt(math.Pi*float64(m.A+m.B+m.S)/m.Phi)
}

// Theory is the rate constant of collision theory in nm^2/ps for a large crowd.
func (m Mix) Theory() float64 { return MeetRate(m.Radius, m.Mass, m.T, m.Phi) * Share(m.Barrier, m.T) }

// Crowd makes the crowd of the mix.
func (m Mix) Crowd(seed, run uint64) (*Crowd, error) {
	if !(m.Phi > 0) {
		return nil, errArgs
	}
	return NewCrowd(m.A, m.B, m.S, m.Side(), m.Radius, m.Mass, m.T, m.Barrier, seed, run)
}

// Steady keeps the numbers of A and B as they are and runs until the theory expects the given number of reactions.
func (m Mix) Steady(events float64, seed, run uint64) (*Crowd, error) {
	c, err := m.Crowd(seed, run)
	if err != nil {
		return nil, err
	}
	if m.A < 1 || m.B < 1 || !(events > 0) {
		return nil, errArgs
	}
	c.Refill = true
	c.Run(events * c.L * c.L / (m.Theory() * float64(m.A) * float64(m.B)))
	return c, nil
}

// HalfLife is the time in ps in which half of A is gone, by the theory. It wants no more A than B.
func (m Mix) HalfLife() float64 {
	a, b, k := float64(m.A), float64(m.B), m.Theory()/(m.Side()*m.Side())
	if m.A == m.B {
		return 1 / (k * a)
	}
	return math.Log((2*b-a)/b) / (k * (b - a))
}

// Crowding is the factor by which hard discs that cover the part phi of the area meet more often than points do: the
// value of the pair distribution at contact, (1 - 7 phi/16)/(1 - phi)^2 (Henderson 1975, doi 10.1080/00268977500102511).
func Crowding(phi float64) float64 { return (1 - 7*phi/16) / ((1 - phi) * (1 - phi)) }

// MeetRate is the constant Z of the meetings of A and B in nm^2/ps: Z [A][B] is their number for each time and area. In
// a flat gas a disc of radius r sweeps a strip of the width 4r, and the mean speed of a pair is sqrt(pi R T/m).
func MeetRate(radius, mass, T, phi float64) float64 {
	return 4 * radius * math.Sqrt(math.Pi*R*T/mass) * Crowding(phi)
}

// Share is the part of the meetings with the energy ea or more along the line of centres in a large crowd: exp(-ea/RT).
func Share(ea, T float64) float64 { return math.Exp(-ea / (R * T)) }

// ShareOf is the same part for a crowd of n discs whose total energy (n - 1) R T cannot change. It comes to Share as n
// grows.
func ShareOf(n int, ea, T float64) float64 {
	return math.Pow(math.Max(0, 1-ea/(float64(n-1)*R*T)), float64(n)-1.5)
}

// Left is what is left of a at the time t when A + B -> C + D follows the rate law k[A][B] from a and b.
func Left(a, b, k, t float64) float64 {
	if math.Abs(a-b) < 1e-9*(a+b) {
		return a / (1 + k*a*t)
	}
	e := math.Exp(-k * (b - a) * t)
	return a * (b - a) * e / (b - a*e)
}
