// Package bottle finds how much of each species is in a bottle of water.
// It needs a list of species with their constants, and the totals of what was put in.
package bottle

import (
	"fmt"
	"math"
)

// region species
// Parts says how often each building stone stands in a species.
// A number below zero says that something was taken away.
type Parts map[string]int

// A Species is one kind of particle in the water.
type Species struct {
	Name   string
	LogK   float64 // for amounts in mol/L; a building stone has 0
	Charge int
	Parts  Parts
}

// endregion

// A Result is what the program found in the bottle.
type Result struct {
	Stones  []string           // the building stones, in the order of the list
	Logs    []float64          // the lg of the amount of each stone
	Amounts map[string]float64 // of each species, in mol/L
	Misses  []float64          // the miss at the start and after each step, as a share
	atPH    float64            // what the salt takes from the pH; 0 when nobody asked for it
}

// Steps says how many steps the walk had.
func (r Result) Steps() int {
	return len(r.Misses) - 1
}

// PH gives the pH.
func (r Result) PH() float64 {
	return -math.Log10(r.Amounts["H+"]) - r.atPH
}

// region totals
// Totals says how much of each stone was put in. The recipe is written with names of the list.
// Water in the recipe counts nothing, so leave it out.
func Totals(species []Species, recipe map[string]float64) (map[string]float64, error) {
	totals := map[string]float64{}
	left := len(recipe)
	for _, s := range species {
		amount, found := recipe[s.Name]
		if !found {
			continue
		}
		left--
		for stone, count := range s.Parts {
			totals[stone] = totals[stone] + float64(count)*amount
		}
	}
	if left > 0 {
		return nil, unknownName(species, recipe)
	}
	return totals, nil
}

// endregion

// longest is the longest step that we allow: one power of ten.
const longest = 1.0

// Solve finds the amounts of all species from the totals of the stones, in mol/L.
func Solve(species []Species, totals map[string]float64) (Result, error) {
	t, err := newTable(species, totals)
	if err != nil {
		return Result{}, err
	}
	x := make([]float64, len(t.stones))
	for j := range x {
		x[j] = -7 // the first guess: a ten-millionth of a mole for each stone
	}
	// region walk
	misses := []float64{}
	for step := 0; step <= 100; step++ {
		misses = append(misses, t.miss(x))
		if misses[step] < 1e-9 {
			return t.result(x, misses), nil
		}
		change, err := t.step(x)
		if err != nil {
			return Result{}, err
		}
		shorten(change, longest)
		for j := range x {
			x[j] = x[j] + change[j]
		}
	}
	return Result{}, fmt.Errorf("after 100 steps the totals still miss by a share of %.2g", misses[100])
	// endregion
}

// region shorten
// shorten makes all changes smaller by the same factor, until the largest one is not longer than most.
func shorten(change []float64, most float64) {
	largest := 0.0
	for _, d := range change {
		largest = math.Max(largest, math.Abs(d))
	}
	if largest <= most {
		return
	}
	for j := range change {
		change[j] = change[j] * most / largest
	}
}

// endregion

// FirstStep takes the first step of the walk in two ways: with plain amounts and with logarithms.
// Both use the same slopes. It gives the new amount of each stone, in mol/L.
func FirstStep(species []Species, totals map[string]float64) (plain, logs []float64, err error) {
	t, err := newTable(species, totals)
	if err != nil {
		return nil, nil, err
	}
	const start = 1e-7
	x := make([]float64, len(t.stones))
	for j := range x {
		x[j] = math.Log10(start)
	}
	change, err := t.step(x)
	if err != nil {
		return nil, nil, err
	}
	// region first
	for _, d := range change {
		plain = append(plain, start*(1+math.Ln10*d)) // along the tangent
	}
	shorten(change, longest)
	for _, d := range change {
		logs = append(logs, start*math.Pow(10, d)) // along the ladder
	}
	// endregion
	return plain, logs, nil
}

// region charge
// Charge adds the charges of all amounts, in moles of charge in a litre.
func Charge(species []Species, amounts map[string]float64) float64 {
	sum := 0.0
	for _, s := range species {
		sum = sum + float64(s.Charge)*amounts[s.Name]
	}
	return sum
}

// endregion

// Strength is the ionic strength in mol/L: half the sum of the amounts, each times the square of its charge.
func Strength(species []Species, amounts map[string]float64) float64 {
	sum := 0.0
	for _, s := range species {
		sum = sum + float64(s.Charge*s.Charge)*amounts[s.Name]
	}
	return sum / 2
}
