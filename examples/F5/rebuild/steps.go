package rebuild

import (
	"math"

	"github.com/tamnd/chemistry3-handbook/examples/F5/fit"
)

// region rate
// Rate is one point of the plots: a run, and what it had made after a fixed time.
type Rate struct {
	Name  float64
	Start float64 // the dye at the start, µmol/L
	Mean  float64 // the mean rate, µmol/L in a minute
	Log   float64 // ln(start/left) divided by the time, per minute
	Line  int     // the line of readings.csv just before that time
}

// Rates gives the point of each run after t seconds.
func Rates(runs []Run, t float64) ([]Rate, error) {
	rates := []Rate{}
	for _, run := range runs {
		left, line, err := run.After(t)
		if err != nil {
			return nil, err
		}
		rates = append(rates, Rate{run.Name, run.Start, (run.Start - left) / t * 60, math.Log(run.Start/left) / t * 60, line})
	}
	return rates, nil
}

// endregion

// left gives what is left of a start s0 (µmol/L) after t seconds. k is K_M and v is V.
// It solves s0 - s + k ln(s0/s) = v t with Newton's method, as in Chapter 5.
func left(s0, k, v, t float64) float64 {
	s := s0 * math.Exp(-v*t/k)
	for range 30 {
		step := (s0 - s + k*math.Log(s0/s) - v*t) / (1 + k/s)
		s = s + step
		if step < 1e-10*s {
			break
		}
	}
	return s
}

// region whole
// Whole fits the law of the whole run to all readings of these runs at once.
// P[0] is K_M in µmol/L and P[1] is V in µmol/L in a second.
func Whole(runs []Run) (fit.Result, error) {
	starts, times := []float64{}, []float64{}
	x, dye := []float64{}, []float64{}
	for _, run := range runs {
		for i := range run.Times {
			x = append(x, float64(len(x)))
			starts = append(starts, run.Start)
			times = append(times, run.Times[i])
			dye = append(dye, run.Dye[i])
		}
	}
	law := func(p []float64, reading float64) float64 {
		i := int(reading)
		return left(starts[i], p[0], p[1], times[i])
	}
	return fit.Fit(law, x, dye, []float64{30, 0.5})
}

// endregion

// region bags
// Bags draws whole runs from a bag, n times, and gives the scatter of K_M and of V.
func Bags(runs []Run, seed, n int) (float64, float64, error) {
	die := fit.Dice(seed)
	manyK, manyV := []float64{}, []float64{}
	for range n {
		chosen := []Run{}
		for _, i := range fit.Draw(len(runs), die) {
			chosen = append(chosen, runs[i])
		}
		again, err := Whole(chosen)
		if err != nil {
			return 0, 0, err
		}
		manyK = append(manyK, again.P[0])
		manyV = append(manyV, again.P[1])
	}
	_, uK := fit.Scatter(manyK)
	_, uV := fit.Scatter(manyV)
	return uK, uV, nil
}

// endregion

// Bent fits the bent curve rate = V s/(K + s) to the points of the first plot. It gives K and V in a minute.
func Bent(rates []Rate) (fit.Result, error) {
	x, y := []float64{}, []float64{}
	for _, r := range rates {
		x, y = append(x, r.Start), append(y, r.Mean)
	}
	return fit.Fit(func(p []float64, s float64) float64 { return p[1] * s / (p[0] + s) }, x, y, []float64{40, 40})
}

// Straight fits the line rate = V - K log to the points of the third plot. It gives K and V in a minute.
func Straight(rates []Rate) (fit.Result, error) {
	x, y := []float64{}, []float64{}
	for _, r := range rates {
		x, y = append(x, r.Log), append(y, r.Mean)
	}
	return fit.Fit(func(p []float64, x float64) float64 { return p[1] - p[0]*x }, x, y, []float64{40, 40})
}
