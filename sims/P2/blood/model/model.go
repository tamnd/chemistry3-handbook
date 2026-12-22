// Package model compares one buffer in two vessels: a bottle with a lid, where the carbon dioxide stays in the water, and
// blood in a body, where the lungs hold the pressure of the carbon dioxide. Strong acid goes into both. README.md has the
// equations.
package model

import (
	"errors"
	"math"

	ph "github.com/tamnd/chemistry3-handbook/sims/P2/ph-solver/model"
)

// The constants for blood plasma at 37 °C.
const (
	PK      = 6.105         // of CO2 and HCO3-, Rocktaeschel and others (2003), doi:10.1186/cc2333
	PerKPa  = 0.0307 / MmHg // mmol of CO2 in a litre for each kPa, from the same paper: 0.0307 for each mmHg
	MmHg    = 0.133322      // kPa
	PKw     = 13.62         // of water at 37 °C; it plays no part before the base is used up
	Bicarb  = 24.0          // mmol/L, a person at rest
	AtRest  = 40 * MmHg     // kPa, the pressure of CO2 in this person
	mostOne = 1000.0        // mmol/L and kPa: the largest value that the package takes
)

// Blood is what is there before the acid comes: the base and the pressure of the carbon dioxide.
type Blood struct {
	Base     float64 // HCO3-, mmol/L
	Pressure float64 // kPa
}

// State is one vessel after the acid. The concentrations are in mmol/L.
type State struct {
	PH, HCO3, CO2 float64
	H, OH         float64
	Capacity      float64 // mmol/L of strong acid for one step of pH, at this place
	Gone          float64 // the CO2 that has left the water; below 0 when it came in
}

var errBad = errors.New("want a base, a pressure and an acid from 0 to 1000, and the first two above 0")

func good(x float64) bool { return x > 0 && x <= mostOne }

func (b Blood) check(acid float64) error {
	if !good(b.Base) || !good(b.Pressure) || !(acid >= 0 && acid <= mostOne) {
		return errBad
	}
	return nil
}

// dissolved gives the CO2 in the water in mol/L.
func (b Blood) dissolved() float64 { return PerKPa * b.Pressure / 1000 }

// strong gives the charge of the ions that take no part, in mol/L, for b at rest and the acid in it.
func (b Blood) strong(acid float64) float64 {
	h := math.Pow(10, -PK) * b.dissolved() / (b.Base / 1000)
	return b.Base/1000 + math.Pow(10, -PKw)/h - h - acid/1000
}

// Closed gives the bottle with a lid: all the carbon stays in the water.
func (b Blood) Closed(acid float64) (State, error) {
	if err := b.check(acid); err != nil {
		return State{}, err
	}
	m := ph.Mix{PKw: PKw, Strong: b.strong(acid), Families: []ph.Family{{Conc: b.Base/1000 + b.dissolved(), PK: []float64{PK}}}}
	a, err := m.Solve()
	if err != nil {
		return State{}, err
	}
	s := State{PH: a.PH, CO2: 1000 * a.Forms[0][0], HCO3: 1000 * a.Forms[0][1], H: 1000 * a.H, OH: 1000 * a.OH}
	s.Capacity = math.Ln10 * (s.H + s.OH + s.HCO3*s.CO2/(s.HCO3+s.CO2))
	return s, nil
}

// Open gives the blood that breathes: the CO2 in the water stays as it was. Then only h is unknown, and the balance of
// the charges is h^2 + S h - (Kw + Ka s) = 0.
func (b Blood) Open(acid float64) (State, error) {
	if err := b.check(acid); err != nil {
		return State{}, err
	}
	s, c := b.strong(acid), b.dissolved()
	k := math.Pow(10, -PK) * c
	q := math.Pow(10, -PKw) + k
	root := math.Hypot(s, 2*math.Sqrt(q))
	h := (root - s) / 2
	if s > 0 {
		h = 2 * q / (root + s) // the same number without a loss of digits
	}
	x := State{PH: -math.Log10(h), CO2: 1000 * c, HCO3: 1000 * k / h, H: 1000 * h, OH: 1000 * math.Pow(10, -PKw) / h}
	x.Capacity = math.Ln10 * (x.H + x.OH + x.HCO3)
	x.Gone = b.Base - x.HCO3
	return x, nil
}
