// Package model finds all forms of the carbon in sea water from two measured numbers. The unknown is the pH, on the total scale.
// README.md has the equations and says where the constants come from.
package model

import (
	"errors"
	"fmt"
	"math"

	pure "github.com/tamnd/chemistry3-handbook/sims/P2/cave-drip/model"
)

// Constants has the equilibrium constants of a water at one temperature, in mol for each kilogram of it, and what comes with its salt.
type Constants struct {
	K0        float64 // CO2 of the air = CO2 in the water, mol/(kg atm)
	K1        float64 // CO2 + H2O = H+ + HCO3-
	K2        float64 // HCO3- = H+ + CO3--
	KB        float64 // B(OH)3 + H2O = H+ + B(OH)4-
	KW        float64 // H2O = H+ + OH-
	Boron     float64 // all boron, mol/kg
	Calcium   float64 // mol/kg
	Aragonite float64 // CaCO3 (aragonite) = Ca++ + CO3--
}

// Sea gives the constants of sea water. t is in °C and s is the salinity. K0 to KW are those of Chapter 5 of the Guide to Best
// Practices for Ocean CO2 Measurements (2007): Weiss, Lueker and others, Dickson, and Millero. Calcium and aragonite are those of
// Jiang and others (2015), who take aragonite from Mucci.
func Sea(t, s float64) (Constants, error) {
	if !(t >= 2 && t <= 35 && s >= 19 && s <= 43) {
		return Constants{}, fmt.Errorf("the constants hold from 2 to 35 °C and for salinities from 19 to 43, not for %g °C and %g", t, s)
	}
	T, r := t+273.15, math.Sqrt(s)
	ln, h := math.Log(T), T/100
	return Constants{
		K0: math.Exp(sum(93.4517/h, -60.2409, 23.3585*math.Log(h), 0.023517*s, -0.023656*h*s, 0.0047036*h*h*s)),
		K1: math.Pow(10, sum(-3633.86/T, 61.2172, -9.67770*ln, 0.011555*s, -0.0001152*s*s)),
		K2: math.Pow(10, sum(-471.78/T, -25.9290, 3.16967*ln, 0.01781*s, -0.0001122*s*s)),
		KB: math.Exp(sum(-8966.90/T, -2890.53*r/T, -77.942*s/T, 1.728*s*r/T, -0.0996*s*s/T, 148.0248, 137.1942*r, 1.62142*s,
			-24.4344*ln, -25.085*r*ln, -0.2474*s*ln, 0.053105*r*T)),
		KW:        math.Exp(sum(-13847.26/T, 148.9652, -23.6521*ln, 118.67*r/T, -5.977*r, 1.0495*ln*r, -0.01615*s)),
		Boron:     0.000232 / 10.811 * s / 1.80655,
		Calcium:   293.86e-6 * s,
		Aragonite: math.Pow(10, sum(-171.945, -0.077993*T, 2903.293/T, 71.595*math.Log10(T), -0.068393*r, 0.0017276*T*r, 88.135*r/T, -0.10018*s, 0.0059415*s*r)),
	}, nil
}

// Pure gives the constants of pure water, from the simulation cave-drip. It has no boron and no calcium.
func Pure(t float64) (Constants, error) {
	if !(t >= 0 && t <= 90) {
		return Constants{}, fmt.Errorf("the constants hold from 0 to 90 °C, not for %g °C", t)
	}
	c := pure.At(t)
	p := func(x float64) float64 { return math.Pow(10, x) }
	return Constants{K0: p(c.H) * pure.Atm, K1: p(c.C1), K2: p(c.C2), KW: p(c.W)}, nil
}

func sum(xs ...float64) float64 {
	s := 0.0
	for _, x := range xs {
		s += x
	}
	return s
}

// Water is one kilogram of water at rest. All amounts are in mol/kg.
type Water struct {
	PH         float64
	Alkalinity float64 // the protons that its bases can take
	Carbon     float64 // all dissolved carbon
	Pressure   float64 // the CO2 of the air that is at rest with it, atm
	CO2        float64
	HCO3       float64
	CO3        float64
	Borate     float64
	OH         float64
	H          float64
	Omega      float64 // [Ca++][CO3--]/K of aragonite, 1 when the water is full; 0 when there is no calcium
}

// at fills in all amounts from the pH and the free CO2.
func (k Constants) at(ph, co2 float64) Water {
	h := math.Pow(10, -ph)
	w := Water{PH: ph, H: h, OH: k.KW / h, CO2: co2, HCO3: k.K1 * co2 / h, CO3: k.K1 * k.K2 * co2 / (h * h), Pressure: co2 / k.K0}
	if k.Boron > 0 {
		w.Borate = k.Boron * k.KB / (k.KB + h)
	}
	if k.Aragonite > 0 {
		w.Omega = k.Calcium * w.CO3 / k.Aragonite
	}
	w.Carbon = w.CO2 + w.HCO3 + w.CO3
	w.Alkalinity = w.HCO3 + 2*w.CO3 + w.Borate + w.OH - w.H
	return w
}

// share is the part of the carbon that is free CO2.
func (k Constants) share(ph float64) float64 {
	h := math.Pow(10, -ph)
	return 1 / (1 + k.K1/h + k.K1*k.K2/(h*h))
}

// Known says which of the four numbers a person has measured. Exactly two of them are set.
type Known struct {
	Alkalinity, Carbon *float64 // mol/kg
	PH                 *float64
	Pressure           *float64 // atm
}

var (
	errTwo  = errors.New("give exactly two of the alkalinity, the carbon, the pH and the pressure of CO2")
	errNone = errors.New("no water has these two numbers together at a pH from 0 to 14")
)

// Solve finds the water. When the pH is not given, it cuts the space from pH 0 to 14 in half until no number is left inside.
func (k Constants) Solve(m Known) (Water, error) {
	given := 0
	for _, x := range []*float64{m.Alkalinity, m.Carbon, m.PH, m.Pressure} {
		if x != nil {
			given++
			if math.IsNaN(*x) || math.IsInf(*x, 0) {
				return Water{}, errTwo
			}
		}
	}
	if given != 2 {
		return Water{}, errTwo
	}
	if m.Carbon != nil && !(*m.Carbon > 0) || m.Pressure != nil && !(*m.Pressure > 0) || m.PH != nil && !(*m.PH >= 0 && *m.PH <= 14) {
		return Water{}, errors.New("want carbon and pressure above 0 and a pH from 0 to 14")
	}
	free := func(ph float64) float64 { // the free CO2 at this pH
		if m.Pressure != nil {
			return k.K0 * *m.Pressure
		}
		return k.share(ph) * *m.Carbon
	}
	if m.PH != nil {
		if m.Alkalinity == nil {
			return k.at(*m.PH, free(*m.PH)), nil
		}
		// The carbon has all the charge that the other ions leave open.
		none, one := k.at(*m.PH, 0), k.at(*m.PH, 1)
		co2 := (*m.Alkalinity - none.Alkalinity) / (one.HCO3 + 2*one.CO3)
		if !(co2 > 0) {
			return Water{}, errNone
		}
		return k.at(*m.PH, co2), nil
	}
	// too is above 0 when the pH is too high. It rises with the pH in each case.
	too := func(ph float64) float64 {
		if m.Alkalinity != nil {
			return k.at(ph, free(ph)).Alkalinity - *m.Alkalinity
		}
		return k.K0**m.Pressure - k.share(ph)**m.Carbon
	}
	low, high := 0.0, 14.0
	if too(low) > 0 || too(high) < 0 {
		return Water{}, errNone
	}
	for {
		mid := (low + high) / 2
		if mid <= low || mid >= high {
			break
		}
		if too(mid) > 0 {
			high = mid
		} else {
			low = mid
		}
	}
	return k.at(low, free(low)), nil
}
