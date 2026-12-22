// Package model finds what water dissolves from limestone when there is carbon dioxide, and what it leaves behind when
// the gas goes. The unknown is the pH, and the charges of all ions must add up to zero. README.md has the equations.
package model

import (
	"errors"
	"math"

	ph "github.com/tamnd/chemistry3-handbook/sims/P2/ph-solver/model"
)

const (
	Atm  = 1.01325 // bar
	Zero = 273.15  // K, at 0 °C
	Mass = 100.09  // g/mol, calcite
)

// Constants has the equilibrium constants at one temperature as log10.
type Constants struct {
	W   float64 // H2O = H+ + OH-
	H   float64 // CO2(g) = CO2(aq), in mol/(kg bar)
	C1  float64 // CO2(aq) + H2O = H+ + HCO3-
	C2  float64 // HCO3- = H+ + CO3--
	Sol float64 // CaCO3 (calcite) = Ca++ + CO3--
}

// fit is a + b T + c/T + d log10 T + e/T^2, the form in which the database keeps log K.
func fit(t, a, b, c, d, e float64) float64 {
	return a + float64(b*t) + c/t + float64(d*math.Log10(t)) + e/(t*t)
}

// At gives the constants at a temperature in °C. The numbers are those of the database wateq4f.dat of PHREEQC, U.S.
// Geological Survey. Its lines for the carbonates are the fits of Plummer and Busenberg (1982), good from 0 to 90 °C.
func At(celsius float64) Constants {
	t := celsius + Zero
	both := -fit(t, 464.1965, 0.09344813, -26986.16, -165.75951, 2248628.9) // CO2 + H2O = 2 H+ + CO3--
	second := -fit(t, 107.8871, 0.03252849, -5151.79, -38.92561, 563713.9)
	return Constants{
		W:   fit(t, -283.971, -0.05069842, 13323, 102.24447, -1119669),
		H:   fit(t, 108.3865, 0.01985076, -6919.53, -40.45154, 669365) - math.Log10(Atm),
		C1:  both - second,
		C2:  second,
		Sol: fit(t, -171.9065, -0.077993, 2839.319, 71.595, 0),
	}
}

// Water is what is in the water apart from the stone and the gas.
type Water struct {
	K         Constants
	Magnesium float64 // Mg++ in mol/L that came with hydrogencarbonate, as from dolomite; it stays in the water
	Salt      float64 // a salt of ions with one charge, such as NaCl, in mol/L; it counts only with Activity
	Activity  bool    // the activity coefficients of Debye and Hückel at 25 °C in place of 1
}

// State is a solution: concentrations in mol/L.
type State struct {
	PH, H, OH, CO2, HCO3, CO3, Ca, Mg float64
	Pressure                          float64 // of the carbon dioxide that is at rest with this water, in bar
	Omega                             float64 // [Ca++][CO3--]/Ksp with activities: 1 when the water is full
	Ionic                             float64 // mol/L
	Charge                            float64 // what is left of the balance of the charges, mol/L
}

// Carbon is all the dissolved carbon.
func (s State) Carbon() float64 { return s.CO2 + s.HCO3 + s.CO3 }

var errBad = errors.New("want pressures and concentrations above 0 and a temperature from 0 to 90 °C")

func good(x float64) bool { return x >= 0 && !math.IsInf(x, 0) }

// species fills in what the pH and the free carbon dioxide fix.
func (w Water) species(x, co2, ionic float64) State {
	one, two := 0.0, 0.0
	if w.Activity {
		one, two = ph.LogGamma(1, ionic), ph.LogGamma(2, ionic)
	}
	s := State{PH: x, CO2: co2, Mg: w.Magnesium}
	s.H, s.OH = math.Pow(10, -x-one), math.Pow(10, w.K.W+x-one)
	s.HCO3 = co2 * math.Pow(10, w.K.C1+x-one)
	s.CO3 = co2 * math.Pow(10, w.K.C1+w.K.C2+2*x-two)
	s.Pressure = co2 * math.Pow(10, -w.K.H)
	return s
}

// full gives the calcium with which the water is saturated.
func (w Water) full(s State, ionic float64) float64 {
	two := 0.0
	if w.Activity {
		two = ph.LogGamma(2, ionic)
	}
	return math.Pow(10, w.K.Sol-2*two) / s.CO3
}

// finish counts the charges, the ionic strength and the saturation.
func (w Water) finish(s State, ionic float64) State {
	s.Charge = 2*(s.Ca+s.Mg-s.CO3) + s.H - s.OH - s.HCO3
	s.Ionic = 2*(s.Ca+s.Mg+s.CO3) + (s.H+s.OH+s.HCO3)/2 + w.Salt
	s.Omega = s.Ca / w.full(s, ionic)
	return s
}

// find halves the range of the pH until no number is left between its ends. The function at gives a state and a number
// that falls when the pH rises. With activities it does so again until the ionic strength stays.
func (w Water) find(at func(x, ionic float64) (State, float64)) (State, error) {
	ionic := 0.0
	for range 500 {
		lo, hi := -2.0, 18.0
		for {
			mid := (lo + hi) / 2
			if mid <= lo || mid >= hi {
				break
			}
			if _, f := at(mid, ionic); f > 0 {
				lo = mid
			} else {
				hi = mid
			}
		}
		s, _ := at(lo, ionic)
		s = w.finish(s, ionic)
		if !w.Activity || math.Abs(s.Ionic-ionic) <= 1e-13*s.Ionic {
			return s, nil
		}
		ionic = s.Ionic
	}
	return State{}, errors.New("the ionic strength does not settle")
}

func (w Water) check(x float64) error {
	if !(x > 0) || !good(x) || !good(w.Magnesium) || !good(w.Salt) || math.IsNaN(w.K.W+w.K.H+w.K.C1+w.K.C2+w.K.Sol) {
		return errBad
	}
	return nil
}

// Open is water with gas and stone: the gas keeps its pressure in bar, and stone dissolves or falls until the water is
// full.
func (w Water) Open(pressure float64) (State, error) {
	if err := w.check(pressure); err != nil {
		return State{}, err
	}
	co2 := pressure * math.Pow(10, w.K.H)
	return w.find(func(x, ionic float64) (State, float64) {
		s := w.species(x, co2, ionic)
		s.Ca = w.full(s, ionic)
		return s, w.finish(s, ionic).Charge
	})
}

// Gas is water with the calcium ca under a gas that keeps its pressure. No stone dissolves or falls.
func (w Water) Gas(pressure, ca float64) (State, error) {
	if err := w.check(pressure); err != nil || !good(ca) {
		return State{}, errBad
	}
	co2 := pressure * math.Pow(10, w.K.H)
	return w.find(func(x, ionic float64) (State, float64) {
		s := w.species(x, co2, ionic)
		s.Ca = ca
		return s, w.finish(s, ionic).Charge
	})
}

// Closed is water that has met no gas after it took up the carbon, and then stands on stone until it is full. Each Ca++
// brings one more carbon.
func (w Water) Closed(carbon float64) (State, error) {
	if err := w.check(1); err != nil || !good(carbon) {
		return State{}, errBad
	}
	return w.find(func(x, ionic float64) (State, float64) {
		s := w.species(x, 1, ionic) // the shares of the forms, for 1 mol/L of CO2
		all := s.Carbon()
		charge := (s.HCO3 + 2*s.CO3) / all // of one mole of carbon, without its sign
		ca := (float64(carbon*charge) + s.OH - s.H - 2*w.Magnesium) / (2 - charge)
		if ca <= 0 {
			return s, 1
		}
		s = w.species(x, (carbon+ca)/all, ionic)
		s.Ca = ca
		return s, 1 - ca/w.full(s, ionic)
	})
}

// Stone is the calcite in mg that a litre leaves when its calcium falls from one state to the other.
func Stone(before, after State) float64 { return (before.Ca - after.Ca) * Mass * 1000 }
