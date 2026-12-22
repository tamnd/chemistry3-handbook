// Package model follows the pH while a solution from a burette runs into a flask, and computes the buffer capacity.
// The pH of each mixture comes from sims/P2/ph-solver/model. README.md has the equations.
package model

import (
	"errors"
	"math"

	ph "github.com/tamnd/chemistry3-handbook/sims/P2/ph-solver/model"
)

// A Titration has a solution in the flask and one in the burette. Volumes are in any unit, the same for both.
type Titration struct {
	Flask, Burette ph.Mix
	Volume         float64 // of the flask at the start
}

var errBad = errors.New("want a volume above 0 in the flask, 0 or more from the burette, the same pKw, and no activities")

// Mixed gives the solution in the flask after the volume v has run in. The volumes add up.
func (t Titration) Mixed(v float64) (ph.Mix, error) {
	if !(t.Volume > 0) || math.IsInf(t.Volume, 0) || !(v >= 0) || math.IsInf(v, 0) || t.Flask.PKw != t.Burette.PKw || t.Flask.Activity || t.Burette.Activity {
		return ph.Mix{}, errBad
	}
	f, b := t.Volume/(t.Volume+v), v/(t.Volume+v)
	m := ph.Mix{PKw: t.Flask.PKw, Strong: float64(f*t.Flask.Strong) + float64(b*t.Burette.Strong)}
	for _, x := range t.Flask.Families {
		x.Conc *= f
		m.Families = append(m.Families, x)
	}
	for _, x := range t.Burette.Families {
		x.Conc *= b
		m.Families = append(m.Families, x)
	}
	return m, nil
}

// Solve gives the pH and all species after the volume v.
func (t Titration) Solve(v float64) (ph.Answer, error) {
	m, err := t.Mixed(v)
	if err != nil {
		return ph.Answer{}, err
	}
	return m.Solve()
}

// charge is the sum of all charges in a litre of m if its pH were x. It is zero at the pH that m has.
func charge(m ph.Mix, x float64) float64 {
	sum := m.Strong + math.Pow(10, -x) - math.Pow(10, x-m.PKw)
	for _, f := range m.Families {
		for i, part := range f.Fractions(x, 0) {
			sum += float64(float64(f.Charge-i) * f.Conc * part)
		}
	}
	return sum
}

// At gives the volume that brings the flask to the pH x, and false when no volume does. It needs no search: at this pH
// each litre of the flask lacks a known charge, and each litre from the burette brings a known charge.
func (t Titration) At(x float64) (float64, bool) {
	v := -t.Volume * charge(t.Flask, x) / charge(t.Burette, x)
	return v, v >= 0 && !math.IsInf(v, 0)
}

// Capacity is the buffer capacity of a solution at the pH x: the strong base in mol/L that lifts the pH by one unit, if
// the pH kept rising as at this place. For a weak acid of the concentration c it is
//
//	ln(10) (c Ka h/(Ka + h)^2 + h + Kw/h).
//
// For an acid with more protons the first term is c times the variance of the number of protons that a molecule has.
func Capacity(m ph.Mix, x float64) float64 {
	sum := math.Pow(10, -x) + math.Pow(10, x-m.PKw)
	for _, f := range m.Families {
		p := f.Fractions(x, 0)
		for i := range p {
			for j := range i {
				sum += float64(f.Conc * p[i] * p[j] * float64((i-j)*(i-j)))
			}
		}
	}
	return math.Ln10 * sum
}

// Slope reads the capacity from the slope of the titration curve at the pH x. A small volume dv brings the charge
// q dv, less what it needs to come to the pH of the flask, so
//
//	capacity = (charge of a litre from the burette at this pH) / (volume in the flask) dv/dpH.
//
// Close to the pH of the burette the curve runs level for ever, so the program takes the slope of the part of the burette
// in the flask, v/(v + volume), which stays smooth there. It uses two places on the curve, each 0.001 away in pH.
func (t Titration) Slope(x float64) float64 {
	const d = 0.001
	part := func(x float64) float64 {
		f := charge(t.Flask, x)
		return f / (f - charge(t.Burette, x))
	}
	return (charge(t.Burette, x) - charge(t.Flask, x)) * (part(x+d) - part(x-d)) / (2 * d)
}

// Equivalence gives the volume at which the strong base of the burette has taken k protons from each molecule of the only
// acid in the flask. For k = 0.5 it is the way to the middle of the first step. It is false when there is no such volume.
func (t Titration) Equivalence(k float64) (float64, bool) {
	if len(t.Flask.Families) != 1 || len(t.Burette.Families) > 0 || t.Burette.Strong == 0 {
		return 0, false
	}
	f := t.Flask.Families[0]
	v := t.Volume * (float64(f.Conc*(k-float64(f.Charge))) - t.Flask.Strong) / t.Burette.Strong
	return v, v > 0
}
