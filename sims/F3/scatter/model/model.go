// Package model lets many people take N readings of one thing each, and gives the exact law of their means and of the
// intervals round them to compare with. One reading scatters by 1 and the true value is 0. README.md has the equations.
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The limits of a run.
const (
	MostReadings = 1000
	MostPeople   = 100000
	MostWork     = 20000000
)

var errBad = errors.New("want 2 to 1000 readings, 1 to 100000 people, not more than 20 million readings in all, and a push from 0 to 100")

// Result is what one person writes down: the mean of the readings and their standard deviation.
type Result struct{ Mean, S float64 }

// Holds says whether the true value lies within k times s/sqrt(n) of the mean.
func (r Result) Holds(k float64, n int) bool {
	return math.Abs(r.Mean) <= k*r.S/math.Sqrt(float64(n))
}

// Draw gives the results of the people. All readings of one person share one push, which is drawn from a bell of the
// width push. The same seed and n give the same people, and a longer run starts with the people of a shorter one.
func Draw(n, people int, push float64, seed uint64) ([]Result, error) {
	if n < 2 || n > MostReadings || people < 1 || people > MostPeople || n*people > MostWork || !(push >= 0 && push <= 100) {
		return nil, errBad
	}
	r := stat.Rand(seed, uint64(n))
	out := make([]Result, people)
	for i := range out {
		g := push * r.NormFloat64()
		var s stat.Sample
		for range n {
			s.Add(g + r.NormFloat64())
		}
		out[i] = Result{s.Mean(), s.SD()}
	}
	return out, nil
}

// Law is the exact law for N readings and a shared push.
type Law struct {
	N    int
	Push float64
}

// SD gives the scatter of the means, sqrt(push^2 + 1/N).
func (l Law) SD() float64 { return math.Sqrt(l.Push*l.Push + 1/float64(l.N)) }

// Holds gives the part of the people who have the true value within k times s/sqrt(N) of their mean. Without a push it
// is the law of Student with N - 1 degrees of freedom. A push makes the mean scatter wider and leaves s as it is.
func (l Law) Holds(k float64) float64 {
	return stat.Student(k/math.Sqrt(1+float64(l.N)*l.Push*l.Push), l.N-1)
}

// T95 is the factor of Student that makes the interval hold the true value in 95 of 100 cases without a push.
func (l Law) T95() float64 { return stat.StudentFactor(0.95, l.N-1) }
