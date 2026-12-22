package main

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// Water is the heat capacity of one gram of liquid water in J/(g K): 75.291 J/(mol K) in thermo/nbs270.yaml, by 18.015.
const Water = 4.18

// Cup is a cup with a reaction in it. The reaction is of the first order: it starts at the time zero, and in each second
// the part K of what is left reacts. The whole liquid and the cup have one temperature.
type Cup struct {
	N    float64 // the extent when all has reacted, mol
	DH   float64 // the reaction enthalpy, kJ/mol
	K    float64 // the rate constant, 1/s
	C    float64 // the heat capacity of the liquid and the cup, J/K
	Loss float64 // the heat that the cup loses for each kelvin above the room, W/K
	T0   float64 // the temperature at the start, °C
	Room float64 // the temperature of the room, °C
}

// State is what the cup is like at one moment.
type State struct {
	Extent float64 // mol
	T      float64 // °C
	Lost   float64 // the heat that has gone into the room, J
}

func (c Cup) rate(s State) State {
	r := c.K * (c.N - s.Extent)
	out := c.Loss * (s.T - c.Room)
	return State{r, (-1000*c.DH*r - out) / c.C, out}
}

func (s State) plus(h float64, d State) State {
	return State{s.Extent + float64(h*d.Extent), s.T + float64(h*d.T), s.Lost + float64(h*d.Lost)}
}

// step is one step of the fourth-order method of Runge and Kutta.
func (c Cup) step(s State, h float64) State {
	a := c.rate(s)
	b := c.rate(s.plus(h/2, a))
	d := c.rate(s.plus(h/2, b))
	e := c.rate(s.plus(h, d))
	return s.plus(h/6, State{a.Extent + 2*b.Extent + 2*d.Extent + e.Extent, a.T + 2*b.T + 2*d.T + e.T, a.Lost + 2*b.Lost + 2*d.Lost + e.Lost})
}

// Curve gives the states at the times 0, every, 2 every and so on up to end (s). It takes equal steps of the length step
// or a little shorter.
func (c Cup) Curve(end, every, step float64) []State {
	n := int(math.Ceil(every/step - 1e-9))
	s := State{T: c.T0}
	out := []State{s}
	for i := 1; float64(i)*every < end+1e-9; i++ {
		for range n {
			s = c.step(s, every/float64(n))
		}
		out = append(out, s)
	}
	return out
}

// Exact is the solution with the formula, for a test. It needs K different from Loss/C.
func (c Cup) Exact(t float64) float64 {
	l := c.Loss / c.C
	rise := -1000 * c.DH * c.N / c.C
	return c.Room + (c.T0-c.Room)*math.Exp(-l*t) + rise*c.K/(c.K-l)*(math.Exp(-l*t)-math.Exp(-c.K*t))
}

// DrawBack puts a line through the readings from the time from on, and follows it back to the time zero. It gives the
// line; its value at zero is A.
func DrawBack(times, temps []float64, from float64) (stat.Line, error) {
	var x, y []float64
	for i, t := range times {
		if t >= from-1e-9 {
			x, y = append(x, t), append(y, temps[i])
		}
	}
	if len(x) < 3 {
		return stat.Line{}, errors.New("want three readings or more on the line")
	}
	return stat.Fit(x, y, nil)
}

// Enthalpy is the reaction enthalpy that the cup gives for a rise of the temperature, in kJ/mol.
func (c Cup) Enthalpy(rise float64) float64 { return -c.C * rise / c.N / 1000 }
