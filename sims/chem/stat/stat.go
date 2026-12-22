// Package stat has the random numbers and the statistics of the simulations. It has no fmt, so that a WebAssembly
// bundle can use it.
package stat

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Rand gives a generator with a seed: the same seed and the same run give the same numbers on every machine. The run
// number separates the runs of one study.
func Rand(seed, run uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, run)) }

// Sample collects numbers and gives their mean and variance (the method of Welford, which does not lose digits).
type Sample struct {
	N    int
	mean float64
	m2   float64
}

// Add adds a number.
func (s *Sample) Add(x float64) {
	s.N++
	d := x - s.mean
	s.mean += d / float64(s.N)
	s.m2 += float64(d * (x - s.mean))
}

// Mean is the mean of the numbers.
func (s *Sample) Mean() float64 { return s.mean }

// Var is the variance, with N - 1 in the denominator.
func (s *Sample) Var() float64 { return s.m2 / float64(s.N-1) }

// SD is the standard deviation.
func (s *Sample) SD() float64 { return math.Sqrt(s.Var()) }

// Err is the standard error of the mean.
func (s *Sample) Err() float64 { return s.SD() / math.Sqrt(float64(s.N)) }

// Line is a straight line y = A + B x fitted to points, with the standard errors of A and B.
type Line struct{ A, B, ErrA, ErrB, Chi2 float64 }

// Fit fits a line by least squares. With err the points have the weights 1/err^2, and the errors of A and B come from
// err. With err nil the points have the same weight, and the errors come from the scatter about the line.
func Fit(x, y, err []float64) (Line, error) {
	n := len(x)
	if len(y) != n || err != nil && len(err) != n || n < 2 || err == nil && n < 3 {
		return Line{}, errors.New("stat: too few points, or lists that differ in length")
	}
	var s, sx, sy float64
	w := make([]float64, n)
	for i := range x {
		w[i] = 1
		if err != nil {
			if !(err[i] > 0) {
				return Line{}, errors.New("stat: an error bar is not positive")
			}
			w[i] = 1 / (err[i] * err[i])
		}
		s += w[i]
		sx += w[i] * x[i]
		sy += w[i] * y[i]
	}
	mx, my := sx/s, sy/s
	var sxx, sxy float64
	for i := range x {
		sxx += w[i] * (x[i] - mx) * (x[i] - mx)
		sxy += w[i] * (x[i] - mx) * (y[i] - my)
	}
	if sxx == 0 {
		return Line{}, errors.New("stat: all the points have the same x")
	}
	l := Line{B: sxy / sxx}
	l.A = my - l.B*mx
	for i := range x {
		d := y[i] - l.A - l.B*x[i]
		l.Chi2 += w[i] * d * d
	}
	v := 1.0
	if err == nil {
		v = l.Chi2 / float64(n-2)
	}
	l.ErrB = math.Sqrt(v / sxx)
	l.ErrA = math.Sqrt(v * (1/s + mx*mx/sxx))
	return l, nil
}

// ChiSquare compares counts with the counts that a law expects. It joins neighbours until each group expects 5 or
// more, and gives chi^2 and the number of groups.
func ChiSquare(got []int, want []float64) (chi2 float64, groups int) {
	var o, e, lastO, lastE float64
	add := func(o, e float64) { chi2 += (o - e) * (o - e) / e }
	for i := range want {
		o += float64(got[i])
		e += want[i]
		if e >= 5 {
			if groups > 0 {
				add(lastO, lastE)
			}
			lastO, lastE = o, e
			groups++
			o, e = 0, 0
		}
	}
	if groups > 0 {
		add(lastO+o, lastE+e) // what is left goes to the last group
	}
	return chi2, groups
}

// Student gives the part of the cases in which the t of Student with that many degrees of freedom lies between -t and t.
// For whole degrees of freedom it is a finite sum in the angle atan(t/sqrt(free)).
func Student(t float64, free int) float64 {
	if free < 1 {
		return math.NaN()
	}
	sin, cos := math.Sincos(math.Atan(t / math.Sqrt(float64(free))))
	if free%2 == 1 {
		sum, term := 0.0, cos
		for k := 3; k <= free; k += 2 {
			sum += term
			term *= cos * cos * float64(k-1) / float64(k)
		}
		return 2 / math.Pi * (math.Atan(t/math.Sqrt(float64(free))) + sin*sum)
	}
	sum, term := 0.0, 1.0
	for k := 2; k <= free; k += 2 {
		sum += term
		term *= cos * cos * float64(k-1) / float64(k)
	}
	return sin * sum
}

// StudentFactor gives the t that holds the part p of the cases, for 0 < p < 1. For p = 0.95 it is the t95 of the tables.
func StudentFactor(p float64, free int) float64 {
	if free < 1 || !(p > 0 && p < 1) {
		return math.NaN()
	}
	low, high := 0.0, 1.0
	for Student(high, free) < p {
		low, high = high, 2*high
	}
	for range 100 {
		mid := (low + high) / 2
		if Student(mid, free) < p {
			low = mid
		} else {
			high = mid
		}
	}
	return (low + high) / 2
}
