// Package balls moves balls that feel only pairs, in a box whose sides lead back into
// each other. Units: nm, ps, g/mol and kJ/mol. They fit together: 1 g/mol (nm/ps)² is
// 1 kJ/mol.
package balls

import (
	"math"
	"math/rand/v2"
)

// R is the gas constant in kJ/(K mol).
const R = 8.314462618e-3

// region box

// Box holds the balls: the places X in nm, the speeds V in nm/ps, and the forces F in
// kJ/(mol nm). Size and Depth are the two numbers of the pair, and Cut is its reach.
type Box struct {
	Side, Mass, Size, Depth, Cut float64
	X, V, F                      [][3]float64
}

// endregion

// Argon puts 108 balls of argon on the places of a crystal, 21.25 in 1 nm³, at rest.
func Argon() *Box {
	b := &Box{Side: math.Cbrt(108 / 21.25), Mass: 39.948, Size: 0.3486, Depth: 118 * R, Cut: 0.8}
	a := b.Side / 3
	for i := 0; i < 27; i++ {
		x, y, z := float64(i/9)*a, float64(i/3%3)*a, float64(i%3)*a
		b.X = append(b.X, [3]float64{x, y, z}, [3]float64{x + a/2, y + a/2, z},
			[3]float64{x + a/2, y, z + a/2}, [3]float64{x, y + a/2, z + a/2})
	}
	b.V = make([][3]float64, len(b.X))
	b.F = make([][3]float64, len(b.X))
	return b
}

// region pair

// pair gives the energy of two balls and the push between them, minus the slope.
func (b *Box) pair(r float64) (energy, push float64) {
	s := math.Pow(b.Size/r, 6)
	return 4 * b.Depth * (s*s - s), 24 * b.Depth * (2*s*s - s) / r
}

// endregion

// region gap

// Gap gives the arrow from the ball j to the nearest copy of the ball i, and its length.
func (b *Box) Gap(i, j int) (d [3]float64, r float64) {
	for c := range d {
		d[c] = b.X[i][c] - b.X[j][c]
		d[c] -= b.Side * math.Round(d[c]/b.Side)
	}
	return d, math.Sqrt(d[0]*d[0] + d[1]*d[1] + d[2]*d[2])
}

// endregion

// region forces

// Forces sets the force on each ball and gives the energy of all pairs. A small
// straight term makes the energy and the push of a pair zero at the cut.
func (b *Box) Forces() float64 {
	energyAtCut, pushAtCut := b.pair(b.Cut)
	sum := 0.0
	for i := range b.F {
		b.F[i] = [3]float64{}
	}
	for i := range b.X {
		for j := 0; j < i; j++ {
			d, r := b.Gap(i, j)
			if r >= b.Cut {
				continue
			}
			energy, push := b.pair(r)
			sum += energy - energyAtCut + pushAtCut*(r-b.Cut)
			for c := range d {
				f := (push - pushAtCut) * d[c] / r
				b.F[i][c] += f
				b.F[j][c] -= f
			}
		}
	}
	return sum
}

// endregion

// region step

// Step moves all balls through the time dt and gives the new energy of the pairs.
// The forces of the old places must be there.
func (b *Box) Step(dt float64) float64 {
	old := append([][3]float64{}, b.F...)
	for i := range b.X {
		for c := range b.X[i] {
			b.X[i][c] += b.V[i][c]*dt + old[i][c]*dt*dt/(2*b.Mass)
		}
	}
	energy := b.Forces()
	for i := range b.V {
		for c := range b.V[i] {
			b.V[i][c] += (old[i][c] + b.F[i][c]) * dt / (2 * b.Mass)
		}
	}
	return energy
}

// endregion

// region shells

// Shells counts the pairs in shells of the given width, up to half of the side.
func (b *Box) Shells(width float64) []int {
	n := make([]int, int(b.Side/2/width))
	for i := range b.X {
		for j := 0; j < i; j++ {
			_, r := b.Gap(i, j)
			if k := int(r / width); k < len(n) {
				n[k]++
			}
		}
	}
	return n
}

// Chance is the number of pairs that a shell would hold if the balls were anywhere.
func (b *Box) Chance(from, to float64) float64 {
	n := float64(len(b.X))
	room := 4 * math.Pi / 3 * (to*to*to - from*from*from)
	return n / 2 * n * room / (b.Side * b.Side * b.Side)
}

// endregion

// region motion

// Motion gives the energy of the motion, and the temperature that belongs to it.
func (b *Box) Motion() (energy, kelvin float64) {
	for _, v := range b.V {
		energy += b.Mass / 2 * (v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
	}
	return energy, 2 * energy / (3 * float64(len(b.V)-1) * R)
}

// endregion

// Scale multiplies all speeds so that they belong to a temperature.
func (b *Box) Scale(kelvin float64) {
	_, now := b.Motion()
	f := math.Sqrt(kelvin / now)
	for i := range b.V {
		for c := range b.V[i] {
			b.V[i][c] *= f
		}
	}
}

// region push

// Push gives each ball a speed by chance. All together they stay in their place.
func (b *Box) Push(kelvin float64, seed uint64) {
	dice := rand.New(rand.NewPCG(seed, 0))
	mean := [3]float64{}
	for i := range b.V {
		for c := range b.V[i] {
			b.V[i][c] = 2*dice.Float64() - 1
			mean[c] += b.V[i][c] / float64(len(b.V))
		}
	}
	for i := range b.V {
		for c := range b.V[i] {
			b.V[i][c] -= mean[c]
		}
	}
	b.Scale(kelvin)
}

// endregion

// Order is 1 when each ball is on a place of the crystal of Argon, and near 0 when the
// balls are anywhere.
func (b *Box) Order() float64 {
	sum := 0.0
	for _, x := range b.X {
		for c := range x {
			sum += math.Cos(12*math.Pi*x[c]/b.Side) / float64(3*len(b.X))
		}
	}
	return sum
}
