// Package dice lets single molecules act by chance. Every function that throws dice
// takes them as r, so that the same seed gives the same story again.
package dice

import (
	"fmt"
	"math"
	"math/rand/v2"
)

// region next

// Next gives the number that comes after last: multiply by a, add c, and keep the
// rest of the division by m.
func Next(last, a, c, m int) int {
	return (a*last + c) % m
}

// endregion

// region seeded

// New gives dice that begin at the seed.
func New(seed uint64) *rand.Rand {
	return rand.New(rand.NewPCG(seed, 0))
}

// endregion

// region steps

// Steps follows n copies. In each step every copy that is left goes with the given
// chance. It gives the copies that are left at the start and after each step.
func Steps(n, steps int, chance float64, r *rand.Rand) []int {
	left := []int{n}
	for i := 0; i < steps; i++ {
		gone := 0
		for j := 0; j < n; j++ {
			if r.Float64() < chance {
				gone++
			}
		}
		n = n - gone
		left = append(left, n)
	}
	return left
}

// endregion

// region decay

// Decay gives the time at which each of n copies goes, in the order in which they
// go. The rate constant k is for one copy, and the times are in the unit of 1/k.
func Decay(n int, k float64, r *rand.Rand) []float64 {
	times := []float64{}
	t := 0.0
	for n > 0 {
		wait := -math.Log(1-r.Float64()) / (float64(n) * k)
		t = t + wait
		times = append(times, t)
		n = n - 1
	}
	return times
}

// endregion

// Check says what is wrong with a number of copies or with a rate constant.
func Check(n int, k float64) error {
	if n < 0 {
		return fmt.Errorf("copies: found %d, and a number of copies is 0 or more", n)
	}
	if !(k > 0) || math.IsInf(k, 1) {
		return fmt.Errorf("rate constant: found %g, and it must be a number above 0", k)
	}
	return nil
}

// region inside

// Inside throws points into a square with the side 1 and gives the share that lies
// in the quarter circle.
func Inside(points int, r *rand.Rand) float64 {
	inside := 0
	for i := 0; i < points; i++ {
		x, y := r.Float64(), r.Float64()
		if x*x+y*y < 1 {
			inside++
		}
	}
	return float64(inside) / float64(points)
}

// endregion

// region levels

// Levels lets one molecule move between two levels, with the rule of Metropolis.
// The gap is the energy between them, divided by kT. It gives the share of the
// moves after which the molecule is on the upper level.
func Levels(gap float64, moves int, r *rand.Rand) float64 {
	level, up := 0, 0
	for i := 0; i < moves; i++ {
		next := 1 - level
		climb := float64(next-level) * gap
		if climb <= 0 || r.Float64() < math.Exp(-climb) {
			level = next
		}
		up = up + level
	}
	return float64(up) / float64(moves)
}

// endregion

// Ladder does the same on a ladder of n levels, each one gap above the last. A die
// says whether the molecule tries to go up or down. A step off the ladder is
// refused. It gives the share of each level.
func Ladder(n int, gap float64, moves int, r *rand.Rand) []float64 {
	level, seen := 0, make([]float64, n)
	for i := 0; i < moves; i++ {
		next := level - 1
		if r.Float64() < 0.5 {
			next = level + 1
		}
		if next >= 0 && next < n {
			climb := float64(next-level) * gap
			if climb <= 0 || r.Float64() < math.Exp(-climb) {
				level = next
			}
		}
		seen[level]++
	}
	for i := range seen {
		seen[i] = seen[i] / float64(moves)
	}
	return seen
}

// MeanSpread gives the mean of the numbers and their standard deviation. It needs
// at least two numbers.
func MeanSpread(numbers []float64) (mean, spread float64) {
	for _, x := range numbers {
		mean = mean + x
	}
	mean = mean / float64(len(numbers))
	for _, x := range numbers {
		spread = spread + (x-mean)*(x-mean)
	}
	return mean, math.Sqrt(spread / float64(len(numbers)-1))
}
