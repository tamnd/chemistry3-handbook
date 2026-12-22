package main

import (
	"math"
	"math/rand/v2"
)

// The exact constants of the SI, and what follows from them. The reader does not use NA: the program puts it in, and the
// analysis must find it again.
const (
	NA    = 6.02214076e23
	E     = 1.602176634e-19 // C
	R     = 8.314462618     // J/(mol K)
	Warm  = 298.15          // K, 25 °C
	Bar   = 100.0           // kPa
	Molar = R * Warm / Bar  // L/mol, the volume of one mole of gas at 25 °C and 1 bar, 24.79
)

// Vapour is the vapour pressure of water in kPa at T kelvin, from 273 K to 303 K, by the line in the NIST WebBook.
func Vapour(t float64) float64 { return 100 * math.Pow(10, 5.40221-1838.675/(t-31.737)) }

// Run is one filling of the tube.
type Run struct {
	Current float64 // the mean current, A
	Fall    float64 // the part of the current that is lost from the start of a run to its end
	Time    float64 // s
	T       float64 // K
	P       float64 // kPa
}

// Moles is the hydrogen that forms in t seconds: one molecule for two electrons.
func (r Run) Moles(t float64) float64 {
	q := r.Current * t * (1 + r.Fall/2*(1-t/r.Time)) // the charge of a current that falls in a straight line
	return q / (2 * E * NA)
}

// Volume is the volume in mL that n moles of hydrogen take over water.
func (r Run) Volume(n float64) float64 { return 1000 * n * R * r.T / (r.P - Vapour(r.T)) }

// Reading is what the reader writes down.
type Reading struct {
	Current float64 // the mean of the readings, A
	Time    float64 // s
	V       float64 // mL
	T       float64 // K
	P       float64 // kPa
}

// Result is the analysis of the chapter: the electrons by two, over the hydrogen in moles. With forget the reader takes
// the whole gas for hydrogen.
func (x Reading) Result(forget bool) float64 {
	p := x.P
	if !forget {
		p -= Vapour(x.T)
	}
	dry := x.V / 1000 * p / Bar * Warm / x.T // L at 25 °C and 1 bar
	return x.Current * x.Time / (2 * E) / (dry / Molar)
}

// Errors are the standard errors of one reading.
type Errors struct {
	Meter float64 // the scale of the meter, one part of the current
	Digit float64 // the scatter of one reading of the current, A
	Time  float64 // s
	V     float64 // mL
	T     float64 // K
	P     float64 // kPa
}

// Readings is the number of readings of the current in one run.
const Readings = 20

// Log gives the readings of the current, each in the middle of its part of the run.
func (r Run) Log(e Errors, random *rand.Rand) []float64 {
	scale := 1 + e.Meter*random.NormFloat64()
	log := make([]float64, Readings)
	for i := range log {
		at := (float64(i) + 0.5) / Readings
		log[i] = r.Current*(1+r.Fall*(0.5-at))*scale + e.Digit*random.NormFloat64()
	}
	return log
}

// Read is one virtual kitchen: lost is the part of the hydrogen that does not come into the tube.
func (r Run) Read(e Errors, lost float64, random *rand.Rand) Reading {
	sum := 0.0
	for _, i := range r.Log(e, random) {
		sum += i
	}
	return Reading{
		Current: sum / Readings,
		Time:    r.Time + e.Time*random.NormFloat64(),
		V:       r.Volume(r.Moles(r.Time)*(1-lost)) + e.V*random.NormFloat64(),
		T:       r.T + e.T*random.NormFloat64(),
		P:       r.P + e.P*random.NormFloat64(),
	}
}

// Budget moves each reading by its standard error, one at a time, and gives how far the result moves, as a part of it.
// The last number is the root of the sum of the squares.
func (r Run) Budget(e Errors) (volume, current, time, temperature, pressure, all float64) {
	x := r.Read(Errors{}, 0, rand.New(rand.NewPCG(0, 0)))
	base := x.Result(false)
	move := func(change func(y *Reading, sign float64)) float64 {
		up, down := x, x
		change(&up, 1)
		change(&down, -1)
		return math.Abs(up.Result(false)-down.Result(false)) / 2 / base
	}
	volume = move(func(y *Reading, s float64) { y.V += s * e.V })
	current = math.Hypot(e.Meter, e.Digit/r.Current/math.Sqrt(Readings))
	time = move(func(y *Reading, s float64) { y.Time += s * e.Time })
	temperature = move(func(y *Reading, s float64) { y.T += s * e.T })
	pressure = move(func(y *Reading, s float64) { y.P += s * e.P })
	all = math.Sqrt(volume*volume + current*current + time*time + temperature*temperature + pressure*pressure)
	return
}

// Water is the water round the pencil. It takes up hydrogen, and more slowly the fuller it is.
type Water struct {
	Full float64 // mol, the hydrogen that it can hold
	Time float64 // s: in this time the room that is left for hydrogen falls to 1/e of what it was
}

// Taken is the hydrogen that the water has at t seconds after the current began.
func (w Water) Taken(t float64) float64 { return w.Full * (1 - math.Exp(-t/w.Time)) }
