// Package model draws many small samples from one bell curve, takes the standard deviation s of each, and gives the exact
// law of s to compare with. The true standard deviation is 1. README.md has the equations.
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The limits of a run.
const (
	MostReadings = 100
	MostSamples  = 100000
)

var errBad = errors.New("want 2 to 100 readings and 1 to 100000 samples")

// Sample is one small set of readings with its mean and its standard deviation.
type Sample struct {
	Readings []float64
	Mean, S  float64
}

// Draw gives samples of n readings each. The same seed and n give the same samples, and a longer run starts with the
// samples of a shorter one.
func Draw(n, samples int, seed uint64) ([]Sample, error) {
	if n < 2 || n > MostReadings || samples < 1 || samples > MostSamples {
		return nil, errBad
	}
	r := stat.Rand(seed, uint64(n))
	out := make([]Sample, samples)
	for i := range out {
		var s stat.Sample
		x := make([]float64, n)
		for j := range x {
			x[j] = r.NormFloat64()
			s.Add(x[j])
		}
		out[i] = Sample{Readings: x, Mean: s.Mean(), S: s.SD()}
	}
	return out, nil
}

// Law is the exact law of s for samples of n readings from a bell with the standard deviation 1: (n - 1)s^2 has the law
// of chi squared with n - 1 degrees of freedom.
type Law struct{ N int }

func (l Law) free() float64 { return float64(l.N - 1) }

// Density gives the height of the law at s.
func (l Law) Density(s float64) float64 {
	k := l.free()
	if s < 0 || s == 0 && k > 1 {
		return 0
	}
	g, _ := math.Lgamma(k / 2)
	if s == 0 {
		return 2 * math.Exp(k/2*math.Log(k/2)-g)
	}
	return 2 * math.Exp(k/2*math.Log(k/2)-g+(k-1)*math.Log(s)-k*s*s/2)
}

// Below gives the part of the samples with a standard deviation under s. It goes up in steps of two degrees of freedom
// from the error function (n even) or from 1 - exp(-x) (n odd).
func (l Law) Below(s float64) float64 {
	if s <= 0 {
		return 0
	}
	k := l.free()
	x := k * s * s / 2
	a, p := 0.5, math.Erf(math.Sqrt(x))
	if l.N%2 == 1 {
		a, p = 1, -math.Expm1(-x)
	}
	for ; a < k/2; a++ {
		g, _ := math.Lgamma(a + 1)
		p -= math.Exp(a*math.Log(x) - x - g)
	}
	return math.Max(0, p)
}

// Mean gives the mean of s. It is below 1: a small sample shows too little scatter.
func (l Law) Mean() float64 {
	k := l.free()
	top, _ := math.Lgamma((k + 1) / 2)
	low, _ := math.Lgamma(k / 2)
	return math.Sqrt(2/k) * math.Exp(top-low)
}

// SD gives the scatter of s. The mean of s^2 is 1.
func (l Law) SD() float64 { m := l.Mean(); return math.Sqrt(1 - m*m) }

// Rule is the short formula of the text for the uncertainty of s as a part of s, 1/sqrt(2(n - 1)).
func (l Law) Rule() float64 { return 1 / math.Sqrt(2*l.free()) }
