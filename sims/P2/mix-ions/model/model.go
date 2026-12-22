// Package model mixes two clear salt solutions and says which solid falls out and which ions stay. The ions are ideal:
// the solubility product is a product of concentrations. README.md says what this leaves out.
package model

import (
	"fmt"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/P2/balance/model"
)

// Salt is a salt as its two ions. P and Q are the numbers of plus and of minus ions in one unit.
type Salt struct {
	Plus, Minus string
	P, Q        int
}

// Salts are the salts that you can have in a bottle.
var Salts = map[string]Salt{
	"CaCl2":   {"Ca^2+", "Cl-", 1, 2},
	"BaCl2":   {"Ba^2+", "Cl-", 1, 2},
	"NaCl":    {"Na+", "Cl-", 1, 1},
	"KCl":     {"K+", "Cl-", 1, 1},
	"AgNO3":   {"Ag+", "NO3-", 1, 1},
	"NaNO3":   {"Na+", "NO3-", 1, 1},
	"Na2CO3":  {"Na+", "CO3^2-", 2, 1},
	"K2CO3":   {"K+", "CO3^2-", 2, 1},
	"MgSO4":   {"Mg^2+", "SO4^2-", 1, 1},
	"Na2SO4":  {"Na+", "SO4^2-", 2, 1},
	"NaOH":    {"Na+", "OH-", 1, 1},
	"Ba(OH)2": {"Ba^2+", "OH-", 1, 2},
}

// Solid is a salt that can fall out. G is the standard Gibbs energy of formation of the solid in kJ/mol and M the molar
// mass in g/mol.
type Solid struct {
	Name string
	Salt
	G, M float64
}

// Solids are the solids that the program knows, and Ions the Gibbs energies of their ions. The numbers are from
// thermo/nbs270.yaml, and a test compares them. The masses are from the standard atomic weights in style/elements.yaml.
var (
	Solids = []Solid{
		{"AgCl", Salt{"Ag+", "Cl-", 1, 1}, -109.79, 143.32},
		{"BaSO4", Salt{"Ba^2+", "SO4^2-", 1, 1}, -1362.2, 233.39},
		{"CaCO3", Salt{"Ca^2+", "CO3^2-", 1, 1}, -1128.79, 100.09},
		{"Mg(OH)2", Salt{"Mg^2+", "OH-", 1, 2}, -833.51, 58.32},
	}
	Ions = map[string]float64{
		"Ag+": 77.11, "Ba^2+": -560.77, "Ca^2+": -553.58, "Mg^2+": -454.8,
		"Cl-": -131.23, "SO4^2-": -744.53, "CO3^2-": -527.81, "OH-": -157.24,
	}
)

// rt is RT in kJ/mol at 298.15 K.
const rt = 8.31446261815324e-3 * 298.15

// Ksp is the solubility product at 25 °C, from the Gibbs energies.
func (s Solid) Ksp() float64 {
	d := float64(s.P)*Ions[s.Plus] + float64(s.Q)*Ions[s.Minus] - s.G
	return math.Exp(-d / rt)
}

// Pour is a bottle: its salt, the volume in mL and the concentration in mol/L.
type Pour struct {
	Salt      string
	Vol, Conc float64
}

// Fallen is a solid with its amount in mmol, its mass in g, and the ion that limits it.
type Fallen struct {
	Name      string  `json:"name"`
	Amount    float64 `json:"mmol"`
	Mass      float64 `json:"g"`
	Limiting  string  `json:"limiting"`
	Ksp       float64 `json:"ksp"`
	FullGrams float64 `json:"g_if_nothing_stays"`
}

// Result is the glass after the mixing. The amounts are in mmol, and mmol in one mL is mol/L.
type Result struct {
	Vol    float64            `json:"mL"`
	Before map[string]float64 `json:"before_mmol"`
	Left   map[string]float64 `json:"left_mmol"`
	Solids []Fallen           `json:"solids"`
}

// Mix pours a and b together. The two volumes add up. ksp has solubility products that replace those of the table.
//
// Each salt gives one plus and one minus ion, so there are two new pairs, and they share no ion. When the two salts have
// an ion in common, there is no new pair and nothing falls. So each solid can be found by itself.
func Mix(a, b Pour, ksp map[string]float64) (Result, error) {
	r := Result{Vol: a.Vol + b.Vol, Before: map[string]float64{}, Left: map[string]float64{}}
	for _, p := range []Pour{a, b} {
		s, ok := Salts[p.Salt]
		if !ok {
			return r, fmt.Errorf("the program does not know the salt %q", p.Salt)
		}
		if !(p.Vol >= 0) || !(p.Conc >= 0) || math.IsInf(p.Vol*p.Conc, 0) {
			return r, fmt.Errorf("%s: a volume and a concentration are zero or more", p.Salt)
		}
		r.Before[s.Plus] += float64(s.P) * p.Vol * p.Conc
		r.Before[s.Minus] += float64(s.Q) * p.Vol * p.Conc
	}
	if r.Vol == 0 {
		return r, fmt.Errorf("both glasses are empty")
	}
	for ion, n := range r.Before {
		r.Left[ion] = n
	}
	for _, s := range Solids {
		k, ok := ksp[s.Name]
		if !ok {
			k = s.Ksp()
		}
		if !(k > 0) {
			return r, fmt.Errorf("%s: a solubility product is more than zero", s.Name)
		}
		if f, ok := fall(s, k, r.Vol, r.Left); ok {
			r.Solids = append(r.Solids, f)
		}
	}
	return r, nil
}

// fall takes the solid s out of the ions in left. First all of it falls, until one ion is at zero. Then an amount x goes
// back into the water, until the product of the concentrations is ksp. The way over x keeps the small rest exact: it is
// never a difference of two large numbers.
func fall(s Solid, ksp, vol float64, left map[string]float64) (Fallen, bool) {
	p, q := float64(s.P), float64(s.Q)
	plus, minus := left[s.Plus], left[s.Minus]
	if plus == 0 || minus == 0 {
		return Fallen{}, false
	}
	full, limiting := plus/p, s.Plus
	if minus/q < full {
		full, limiting = minus/q, s.Minus
	}
	restPlus, restMinus := math.Max(plus-p*full, 0), math.Max(minus-q*full, 0)
	if limiting == s.Plus {
		restPlus = 0
	} else {
		restMinus = 0
	}
	product := func(x float64) float64 {
		return math.Pow((restPlus+p*x)/vol, p) * math.Pow((restMinus+q*x)/vol, q)
	}
	if product(full) <= ksp { // all of it stays in the water
		return Fallen{}, false
	}
	lo, hi := 0.0, full
	for {
		mid := lo + (hi-lo)/2
		if mid <= lo || mid >= hi {
			break
		}
		if product(mid) < ksp {
			lo = mid
		} else {
			hi = mid
		}
	}
	left[s.Plus], left[s.Minus] = restPlus+p*hi, restMinus+q*hi
	n := full - hi
	return Fallen{s.Name, n, n * s.M / 1000, limiting, ksp, full * s.M / 1000}, true
}

// Atoms counts the atoms of each element in mmol, and the charge under the name "charge", for ions and solids together.
func Atoms(ions map[string]float64, solids []Fallen) (map[string]float64, error) {
	sum := map[string]float64{}
	add := func(name string, n float64) error {
		sp, err := model.Parse(name)
		if err != nil {
			return err
		}
		for e, k := range sp.Atoms {
			sum[e] += float64(k) * n
		}
		sum["charge"] += float64(sp.Charge) * n
		return nil
	}
	for name, n := range ions {
		if err := add(name, n); err != nil {
			return nil, err
		}
	}
	for _, s := range solids {
		if err := add(s.Name, s.Amount); err != nil {
			return nil, err
		}
	}
	return sum, nil
}
