// Package model pours 100 mL with a tool whose line is in the wrong place, by an eye and a hand that slip. It repeats a
// test of N pours many times and gives the exact law to compare with. README.md has the equations.
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The limits of a run, and the rule of Section 4.10: a tool is caught when its lean is 3 or more errors of the mean.
const (
	MostPours   = 1000
	MostStrokes = 1000
	MostTests   = 100000
	MostWork    = 20000000
	Caught      = 3
	Wanted      = 100
)

var errBad = errors.New("want 2 to 1000 pours, 1 to 1000 strokes, 1 to 100000 tests, not more than 20 million strokes in all, a slip above zero, and a line within 100 mL")

// Tool is what a person measures with. A pour of 100 mL is the sum of the strokes. Each stroke slips by its own amount,
// with the scatter Slip in mL, and is wrong by Line, which is the same each time.
type Tool struct {
	Strokes    int
	Slip, Line float64
}

// Test is what a person knows after N pours: their mean and their standard deviation, in mL.
type Test struct{ Mean, S float64 }

// Catches says whether the mean is 3 or more of its own errors away from 100 mL.
func (t Test) Catches(n int) bool {
	return math.Abs(t.Mean-Wanted) >= Caught*t.S/math.Sqrt(float64(n))
}

// Run gives the tests, each of n pours. The same seed and n give the same tests, and a longer run starts with the tests
// of a shorter one.
func (t Tool) Run(n, tests int, seed uint64) ([]Test, error) {
	if n < 2 || n > MostPours || t.Strokes < 1 || t.Strokes > MostStrokes || tests < 1 || tests > MostTests ||
		n*tests*t.Strokes > MostWork || !(t.Slip > 0 && t.Slip <= Wanted) || !(math.Abs(t.Line) <= Wanted) {
		return nil, errBad
	}
	r := stat.Rand(seed, uint64(n))
	out := make([]Test, tests)
	for i := range out {
		var s stat.Sample
		for range n {
			v := 0.0
			for range t.Strokes {
				v += Wanted/float64(t.Strokes) + t.Line + t.Slip*r.NormFloat64()
			}
			s.Add(v)
		}
		out[i] = Test{s.Mean(), s.SD()}
	}
	return out, nil
}

// One gives the scatter of one pour: the squares of the slips add.
func (t Tool) One() float64 { return t.Slip * math.Sqrt(float64(t.Strokes)) }

// Lean gives the error that all pours share: the strokes add the error of the line, and nothing cancels.
func (t Tool) Lean() float64 { return t.Line * float64(t.Strokes) }

// OfMean gives the scatter of the mean of n pours.
func (t Tool) OfMean(n int) float64 { return t.One() / math.Sqrt(float64(n)) }

// Catches gives the part of the tests of n pours that catch the tool. The mean is a bell with the width OfMean round the
// lean. The standard deviation of the n pours has the law of chi with n - 1 degrees of freedom, and the sum goes over it.
func (t Tool) Catches(n int) float64 {
	k := float64(n - 1)
	lean := math.Abs(t.Lean()) / t.OfMean(n)
	g, _ := math.Lgamma(k / 2)
	top := 1 + 9/math.Sqrt(k)
	const steps = 4000
	sum := 0.0
	for i := range steps {
		s := (float64(i) + 0.5) * top / steps
		f := 2 * math.Exp(k/2*math.Log(k/2)-g+(k-1)*math.Log(s)-k*s*s/2)
		sum += f * (above(Caught*s-lean) + above(Caught*s+lean))
	}
	return sum * top / steps
}

// above gives the part of a bell of the width 1 beyond z.
func above(z float64) float64 { return math.Erfc(z/math.Sqrt2) / 2 }
