// Package model crystallizes a solid with some dirt from hot water, again and again, and keeps the books of both: what is
// in the crystals, what stays in the mother liquor and what the washing takes.
package model

import (
	"fmt"
	"math"
)

// Curve is a solubility curve in water: grams of the solid in 100 g of water at temperatures in °C.
type Curve struct{ T, S []float64 }

// At reads the curve on straight lines between its rows.
func (c Curve) At(t float64) float64 {
	for i := 1; i < len(c.T); i++ {
		if t <= c.T[i] {
			return c.S[i-1] + (c.S[i]-c.S[i-1])*(t-c.T[i-1])/(c.T[i]-c.T[i-1])
		}
	}
	return c.S[len(c.S)-1]
}

// inWater turns grams in 1000 g of solution into grams in 100 g of water.
func inWater(solution ...float64) []float64 {
	out := make([]float64, len(solution))
	for i, s := range solution {
		out[i] = 100 * s / (1000 - s)
	}
	return out
}

// Curves are four tables of Seidell 1919, as in data/F2/solubility-curves/extract. Magnesium sulfate is not here, because
// its crystals take water along.
var Curves = map[string]Curve{
	"benzoic": {
		[]float64{0, 10, 20, 25, 30, 40, 50, 60, 80, 100},
		[]float64{0.170, 0.210, 0.290, 0.345, 0.410, 0.555, 0.775, 1.155, 2.715, 5.875}},
	"salicylic": {
		[]float64{0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100},
		inWater(1.24, 1.29, 1.35, 1.84, 2, 2.48, 2.98, 3.51, 4.16, 4.89, 6.38, 7.44, 9, 10.94, 13.70, 17.55, 22.08, 27.92, 37.35, 50.48, 75.07)},
	"salt": {
		[]float64{0, 10, 20, 25, 30, 40, 50, 60, 70, 80, 90, 100},
		[]float64{35.63, 35.69, 35.82, 35.92, 36.03, 36.32, 36.67, 37.06, 37.51, 38.00, 38.52, 39.12}},
	"sugar": {
		[]float64{0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100},
		[]float64{179.2, 184.7, 190.5, 197, 203.9, 211.4, 219.5, 228.4, 238.1, 248.7, 260.4, 287.3, 320.4, 362.1, 415.7, 487.2}},
}

// Plan says how a solid is crystallized. All masses are in grams, and Water, Film and Wash belong to the first round. A
// later round has less solid and takes as much less of the three.
type Plan struct {
	Curve     Curve
	Mass      float64 // the raw solid with its dirt
	Dirt      float64 // the dirt in it
	Water     float64
	Hot, Cold float64 // °C
	Film      float64 // the mother liquor that stays between the crystals
	Holds     float64 // grams of the dirt that 100 g of water hold in the cold
	Fits      float64 // how well the dirt fits into the crystal: dirt per product there, divided by the same in the liquor
	Washes    int
	Wash      float64 // the water of one wash, at the cold temperature
}

// Books are the masses of one substance after a round. Crystals, Film, Liquor and Washings add up to the start.
type Books struct{ Crystals, Film, Liquor, Washings float64 }

// Kept is what lies on the filter when the water of the film has dried.
func (b Books) Kept() float64 { return b.Crystals + b.Film }

// Sum is everything.
func (b Books) Sum() float64 { return b.Crystals + b.Film + b.Liquor + b.Washings }

// Round dissolves the masses of product and dirt in hot water, cools, filters and washes.
func (p Plan) Round(product, dirt float64) (pr, di Books, err error) {
	part := (product + dirt) / p.Mass
	water, film, wash := part*p.Water, part*p.Film, part*p.Wash
	if most := p.Curve.At(p.Hot) * water / 100; product > most*(1+1e-12) {
		return pr, di, fmt.Errorf("%.3g g of water hold only %.3g g at %g °C, and there are %.3g g", water, most, p.Hot, product)
	}
	cold := p.Curve.At(p.Cold) / 100 // grams in one gram of water
	stays := math.Min(product, cold*water)
	pr.Crystals = product - stays
	// The dirt is shared out between the crystals and the liquor in the ratio Fits, and then the liquor may be too full.
	if pr.Crystals > 0 && p.Fits > 0 {
		di.Crystals = dirt * p.Fits * pr.Crystals / (stays + p.Fits*pr.Crystals)
	}
	if over := dirt - di.Crystals - p.Holds*water/100; over > 0 {
		di.Crystals += over
	}
	if pr.Crystals == 0 && di.Crystals == 0 { // nothing lies on the filter, so nothing holds a film
		pr.Liquor, di.Liquor = product, dirt
		return pr, di, nil
	}
	f := film / water
	pr.Film, pr.Liquor = f*stays, (1-f)*stays
	free := dirt - di.Crystals
	di.Film, di.Liquor = f*free, (1-f)*free
	for range p.Washes {
		if wash == 0 {
			break
		}
		// The wash fills itself with product from the crystals, and it thins out the dirt of the film.
		take := math.Min(pr.Crystals, cold*wash)
		pr.Crystals -= take
		pr.Washings += take
		gone := di.Film * wash / (film + wash)
		di.Film -= gone
		di.Washings += gone
	}
	return pr, di, nil
}

// Run does the rounds one after the other and gives the product and the dirt that are kept, with the start as the first
// entry. It stops with an error when a round has nothing left to begin with.
func (p Plan) Run(rounds int) (product, dirt []float64, err error) {
	product, dirt = []float64{p.Mass - p.Dirt}, []float64{p.Dirt}
	for i := range rounds {
		if product[i] == 0 {
			return product, dirt, fmt.Errorf("no product is left after round %d", i)
		}
		pr, di, err := p.Round(product[i], dirt[i])
		if err != nil {
			return product, dirt, fmt.Errorf("round %d: %w", i+1, err)
		}
		product, dirt = append(product, pr.Kept()), append(dirt, di.Kept())
	}
	return product, dirt, nil
}
