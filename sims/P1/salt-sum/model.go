package main

import (
	"fmt"
	"math"
)

// Lattice is a crystal of ions with the charges +1 and -1. The ions sit on points with whole coordinates (x, y, z), and
// the ion that we ask stands at (0, 0, 0).
type Lattice struct {
	// Sign is 1 for an ion that pulls the ion in the centre, -1 for one that pushes it, and 0 where no ion is.
	Sign func(x, y, z int) int
	// Near is the distance to the nearest neighbour in steps of the coordinates.
	Near float64
}

// Lattices are the two patterns of the program.
var Lattices = map[string]Lattice{
	// Rock salt: each point has an ion, and each step along an edge changes the sign.
	"salt": {func(x, y, z int) int {
		if (x+y+z)&1 != 0 {
			return 1
		}
		return -1
	}, 1},
	// Caesium chloride: one kind of ion has three even coordinates and the other three odd ones.
	"caesium": {func(x, y, z int) int {
		switch {
		case x&1 != y&1 || y&1 != z&1:
			return 0
		case x&1 != 0:
			return 1
		}
		return -1
	}, math.Sqrt(3)},
}

// Piece is the result for one piece of the crystal.
type Piece struct {
	Sum    float64 // the pulls less the pushes on the ion in the centre, each as 1/r, with r in nearest distances
	Charge float64 // the charge of the piece, with the ion in the centre as +1
	Ions   float64 // the ions of the piece, with the parts of the cut ones
}

// add puts an ion with this weight into the piece. The point (0, 0, 0) counts for the charge and not for the sum.
func (p *Piece) add(l Lattice, x, y, z int, weight float64) {
	s := l.Sign(x, y, z)
	if s == 0 {
		return
	}
	p.Ions += weight
	p.Charge -= float64(s) * weight
	if r2 := x*x + y*y + z*z; r2 > 0 {
		p.Sum += float64(float64(s) * weight * l.Near / math.Sqrt(float64(r2)))
	}
}

// Cube adds up a cube from -k to k in each direction. An ion on a face counts one half, on an edge one quarter and on a
// corner one eighth, as in the cubes of Evjen. The eight corners of the cube are alike, so the sum runs over one of them.
func (l Lattice) Cube(k int) Piece {
	var p Piece
	for x := 0; x <= k; x++ {
		for y := 0; y <= k; y++ {
			for z := 0; z <= k; z++ {
				w := 1.0
				for _, c := range [3]int{x, y, z} {
					if c > 0 {
						w *= 2 // the same place on the other side
					}
					if c == k {
						w /= 2 // cut in half by the wall
					}
				}
				p.add(l, x, y, z, w)
			}
		}
	}
	return p
}

// Shell is a piece that is a ball: all the ions with a distance up to R, in nearest distances, each one whole.
type Shell struct {
	R float64
	Piece
}

// Balls gives the balls up to a radius, one for each distance at which there are ions.
func (l Lattice) Balls(radius float64) []Shell {
	k := int(math.Floor(radius*l.Near + 1e-9))
	most := int(math.Floor(radius*radius*l.Near*l.Near + 1e-9))
	number := make([]int, most+1) // the ions at each squared distance
	sign := make([]int, most+1)   // all of them have the same sign: r^2 is odd where x + y + z is odd
	for x := -k; x <= k; x++ {
		for y := -k; y <= k; y++ {
			for z := -k; z <= k; z++ {
				if r2 := x*x + y*y + z*z; r2 <= most && l.Sign(x, y, z) != 0 {
					number[r2]++
					sign[r2] = l.Sign(x, y, z)
				}
			}
		}
	}
	var out []Shell
	var p Piece
	for r2, n := range number {
		if n == 0 {
			continue
		}
		p.Ions += float64(n)
		p.Charge -= float64(sign[r2] * n)
		if r2 > 0 {
			p.Sum += float64(float64(sign[r2]*n) * l.Near / math.Sqrt(float64(r2)))
			out = append(out, Shell{math.Sqrt(float64(r2)) / l.Near, p})
		}
	}
	return out
}

// The constants of the SI for the energy of a crystal.
const (
	charge = 1.602176634e-19  // C, exact
	mole   = 6.02214076e23    // 1/mol, exact
	vacuum = 8.8541878188e-12 // F/m, CODATA 2022
)

// Energy is what one mole of the salt pays when its ions come together from far away, in kJ/mol, for the sum m, ions
// with z charges each and the nearest distance d in pm. It has only the pull and the push of points.
func Energy(m float64, z int, d float64) (float64, error) {
	if z < 1 || !(d > 0) {
		return 0, fmt.Errorf("want one charge or more and a distance above zero")
	}
	return m * float64(z*z) * mole * charge * charge / (4 * math.Pi * vacuum * d * 1e-12) / 1000, nil
}
