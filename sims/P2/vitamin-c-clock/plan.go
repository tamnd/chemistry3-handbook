package main

import (
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/P2/vitamin-c-clock/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The stock solutions of the home lab, in mmol/L, from the labels and the molar masses of PubChem.
const (
	vitaminC  = 1000 / 176.12 / 0.200           // one tablet of 1000 mg in 200 mL
	molecules = 20 / 253.81 * 1000 / 10         // I2: tincture with 2 g in 100 mL, one part in ten
	atoms     = 2*molecules + 24/149.89*1000/10 // and 2.4 g of sodium iodide in 100 mL
	peroxide  = 30 / 34.015 * 1000              // 3 g in 100 mL
	total     = 15.0                            // mL in one glass
	room      = 22.0                            // °C
)

// Glass is one mixture of the plan: the millilitres of each stock, and the temperature. Water fills it up to total.
type Glass struct{ V, I, P, T float64 }

// The 14 glasses. The first and the eleventh are the same, and the last three are the prediction.
var plan = []Glass{
	{2.4, 3.0, 3.0, room},
	{1.5, 3.0, 3.0, room},
	{3.0, 3.0, 3.0, room},
	{3.6, 3.0, 3.0, room},
	{2.4, 2.0, 3.0, room},
	{2.4, 2.5, 3.0, room},
	{2.4, 3.8, 3.0, room},
	{2.4, 3.0, 1.5, room},
	{2.4, 3.0, 3.0, 10},
	{2.4, 3.0, 3.0, 35},
	{2.4, 3.0, 3.0, room},
	{2.0, 2.8, 3.0, room},
	{2.0, 2.8, 3.0, room},
	{2.0, 2.8, 3.0, room},
}

// The parts of the plan, by index.
var (
	partC    = []int{0, 1, 2, 3, 10}
	partI    = []int{0, 4, 5, 6, 10}
	partP    = []int{0, 7, 10}
	partT    = []int{0, 8, 9, 10}
	partNew  = []int{11, 12, 13}
	baseline = []int{0, 10}
)

// Clock gives the mixture of a glass under one of the laws.
func (g Glass) Clock(l model.Law) model.Clock {
	return model.New(l, g.V*vitaminC/total, g.I*molecules/total, g.I*atoms/total, g.P*peroxide/total, g.T)
}

// Result is what a reader gets from the times of the 14 glasses.
type Result struct {
	B0        float64 // where the line of time against vitamin C meets the axis, mmol/L
	OrderI    float64 // the order in iodide
	OrderP    float64 // the order in peroxide
	Ea        float64 // kJ/mol
	Predicted float64 // the time of the new mixture, s
	Measured  float64 // the mean of its three glasses, s
}

// Errors are the standard errors of the fits, for the scatter given.
type Errors struct{ OrderI, OrderP, Ea float64 }

// analyse does the steps of the lab page. The error of ln t is the relative scatter of the times. The number of iodine
// molecules comes from the label, and B0 is a check of it.
func analyse(t []float64, scatter float64) (Result, Errors, error) {
	var r Result
	var e Errors
	fit := func(part []int, x, y, err func(i int) float64) (stat.Line, error) {
		var xs, ys, es []float64
		for _, i := range part {
			xs, ys, es = append(xs, x(i)), append(ys, y(i)), append(es, err(i))
		}
		return stat.Fit(xs, ys, es)
	}
	mix := func(i int) model.Clock { return plan[i].Clock(model.Law2019) }
	lnRate := func(i int) float64 { return math.Log((mix(i).C0 - mix(i).B0) / t[i]) }
	same := func(int) float64 { return scatter }

	c, err := fit(partC, func(i int) float64 { return mix(i).C0 }, func(i int) float64 { return t[i] }, func(i int) float64 { return scatter * t[i] })
	if err != nil {
		return r, e, err
	}
	r.B0 = -c.A / c.B
	io, err := fit(partI, func(i int) float64 { return math.Log(mix(i).M0) }, lnRate, same)
	if err != nil {
		return r, e, err
	}
	r.OrderI, e.OrderI = io.B, io.ErrB
	p, err := fit(partP, func(i int) float64 { return math.Log(mix(i).P0) }, lnRate, same)
	if err != nil {
		return r, e, err
	}
	r.OrderP, e.OrderP = p.B, p.ErrB
	a, err := fit(partT, func(i int) float64 { return 1 / (plan[i].T + model.Zero) }, lnRate, same)
	if err != nil {
		return r, e, err
	}
	r.Ea, e.Ea = -a.B*model.R/1000, a.ErrB*model.R/1000

	n := mix(partNew[0])
	r.Predicted = (n.C0 - n.B0) / math.Exp(io.A+io.B*math.Log(n.M0))
	for _, i := range partNew {
		r.Measured += t[i] / float64(len(partNew))
	}
	return r, e, nil
}

// scatterTimes gives each time a random factor and rounds it to whole seconds, as a stopwatch and two hands do.
func scatterTimes(exact []float64, scatter float64, seed, run uint64) []float64 {
	r := stat.Rand(seed, run)
	t := make([]float64, len(exact))
	for i := range t {
		t[i] = math.Max(1, math.Round(exact[i]*math.Exp(scatter*r.NormFloat64())))
	}
	return t
}
