// Package model puts new points round one true line again and again, fits the best line each time, and gives the exact
// law of the slopes and constants to compare with. README.md has the equations.
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The limits of a run.
const (
	MostPoints = 100
	MostLines  = 100000
)

var errBad = errors.New("want 3 to 100 values of x that are not all equal, 1 to 100000 lines, and a scatter above zero")

// World is what the simulated chemist cannot see: the places of the points, the true line y = A + B x, and the scatter U
// of one point.
type World struct {
	X       []float64
	A, B, U float64
}

func (w World) check() error {
	if len(w.X) < 3 || len(w.X) > MostPoints || !(w.U > 0) {
		return errBad
	}
	for _, v := range append([]float64{w.A, w.B, w.U}, w.X...) {
		if math.IsNaN(v) || math.IsInf(v, 0) {
			return errBad
		}
	}
	if _, sxx := w.middle(); sxx == 0 {
		return errBad
	}
	return nil
}

// middle gives the mean of the x and the sum of the squares of their distances from it.
func (w World) middle() (mean, sxx float64) {
	for _, x := range w.X {
		mean += x / float64(len(w.X))
	}
	for _, x := range w.X {
		sxx += (x - mean) * (x - mean)
	}
	return mean, sxx
}

// Draw gives the best line of each day. A day has the same true line and new errors from a bell. The same seed gives the
// same days, and a longer run starts with the days of a shorter one.
func (w World) Draw(lines int, seed uint64) ([]stat.Line, error) {
	if err := w.check(); err != nil {
		return nil, err
	}
	if lines < 1 || lines > MostLines {
		return nil, errBad
	}
	r := stat.Rand(seed, uint64(len(w.X)))
	out := make([]stat.Line, lines)
	y := make([]float64, len(w.X))
	for i := range out {
		for j, x := range w.X {
			y[j] = w.A + w.B*x + w.U*r.NormFloat64()
		}
		l, err := stat.Fit(w.X, y, nil)
		if err != nil {
			return nil, err
		}
		out[i] = l
	}
	return out, nil
}

// SlopeSD gives the scatter of the slopes, u/sqrt(Sxx).
func (w World) SlopeSD() float64 { _, sxx := w.middle(); return w.U / math.Sqrt(sxx) }

// ConstantSD gives the scatter of the constants, u sqrt(1/N + mean^2/Sxx).
func (w World) ConstantSD() float64 {
	mean, sxx := w.middle()
	return w.U * math.Sqrt(1/float64(len(w.X))+mean*mean/sxx)
}

// Holds gives the part of the lines that have the true slope within k times their own uB, which each line finds from its
// residuals. This is the law of Student with N - 2 degrees of freedom.
func (w World) Holds(k float64) float64 { return stat.Student(k, len(w.X)-2) }

// T95 is the factor of Student for the interval that holds the true slope in 95 of 100 cases.
func (w World) T95() float64 { return stat.StudentFactor(0.95, len(w.X)-2) }
