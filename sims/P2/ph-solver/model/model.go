// Package model finds the pH of a mix of weak acids, weak bases and strong ions in water, and the concentration of each
// species. There is one unknown, the pH. The program looks for the place where the charges in the solution add up to
// zero, by halving. README.md has the equations.
package model

import (
	"errors"
	"math"
)

// PKw is the ion product of water at 25 °C as the book rounds it.
const PKw = 14.00

// A Family is an acid with all the forms that it takes as it gives its protons away, one at a time.
type Family struct {
	Conc   float64   // all the forms together, mol/L
	Charge int       // the charge of the form with the most protons: 0 for CH3COOH and CO2, 1 for NH4+
	PK     []float64 // one pKa for each proton, in the order in which they leave
}

// A Mix is a solution. A weak base is the family of its acid, so 0.10 mol/L of ammonia is {0.10, 1, {9.25}}.
type Mix struct {
	Families []Family
	Strong   float64 // the charge of the ions that take no part in any step, mol/L: Na+ counts +1 and Cl- counts -1
	// Inert is a salt of ions with one charge that is there too, such as NaCl, in mol/L. It changes the answer only
	// with Activity.
	Inert    float64
	PKw      float64
	Activity bool // use the activity coefficients of Debye and Hückel in place of 1
}

// An Answer is the solution of the balance.
type Answer struct {
	PH     float64     // -log10 of the activity of H3O+
	H, OH  float64     // the concentrations of H3O+ and OH-, mol/L
	Forms  [][]float64 // for each family the concentration of each form, the one with the most protons first, mol/L
	Ionic  float64     // the ionic strength, mol/L
	Charge float64     // what is left of the balance of the charges, mol/L
}

var errMix = errors.New("want concentrations of 0 or more, one pKa or more for each acid, and finite numbers")

func finite(x float64) bool { return !math.IsNaN(x) && !math.IsInf(x, 0) }

func (m Mix) check() error {
	if !finite(m.Strong) || !finite(m.PKw) || !finite(m.Inert) || m.Inert < 0 {
		return errMix
	}
	for _, f := range m.Families {
		if !finite(f.Conc) || f.Conc < 0 || len(f.PK) == 0 {
			return errMix
		}
		for _, p := range f.PK {
			if !finite(p) {
				return errMix
			}
		}
	}
	return nil
}

// Slope is the constant A of Debye and Hückel for water at 25 °C, log10(gamma) = -A z^2 sqrt(I) for a small I in mol/L:
//
//	A = e^3 sqrt(2000 N_A) / (8 pi ln(10) (eps0 eps k T)^(3/2))
//
// with the dielectric constant 78.30 of Malmberg and Maryott (1956) and the constants of CODATA.
func Slope() float64 { return slope }

var slope = func() float64 {
	const (
		e    = 1.602176634e-19 // C
		na   = 6.02214076e23   // 1/mol
		k    = 1.380649e-23    // J/K
		eps0 = 8.8541878188e-12
		eps  = 78.30
		t    = 298.15
	)
	return e * e * e * math.Sqrt(2000*na) / (8 * math.Pi * math.Ln10 * math.Pow(eps0*eps*k*t, 1.5))
}()

// LogGamma is log10 of the activity coefficient of an ion with the charge z at the ionic strength i, in the form of
// Debye and Hückel with one size for all ions: -A z^2 sqrt(i)/(1 + sqrt(i)). It is good to a few hundredths up to about
// 0.1 mol/L.
func LogGamma(z int, i float64) float64 {
	s := math.Sqrt(i)
	return -slope * float64(z*z) * s / (1 + s)
}

// Fractions gives the part of a family in each of its forms at one pH and one ionic strength (0 for no activities).
func (f Family) Fractions(ph, ionic float64) []float64 {
	logs := make([]float64, len(f.PK)+1)
	most := 0.0
	logs[0] = -LogGamma(f.Charge, ionic)
	most = logs[0]
	sum := 0.0
	for i, p := range f.PK {
		sum += ph - p                                   // log10 of a(form i+1)/a(form 0)
		logs[i+1] = sum - LogGamma(f.Charge-i-1, ionic) // the same for the concentrations
		most = math.Max(most, logs[i+1])
	}
	total := 0.0
	for i := range logs {
		logs[i] = math.Pow(10, logs[i]-most)
		total += logs[i]
	}
	for i := range logs {
		logs[i] /= total
	}
	return logs
}

// at gives the concentrations at one pH, and the sum of the charges.
func (m Mix) at(ph, ionic float64) Answer {
	a := Answer{PH: ph}
	a.H = math.Pow(10, -ph-LogGamma(1, ionic))
	a.OH = math.Pow(10, ph-m.PKw-LogGamma(1, ionic))
	a.Charge = m.Strong + a.H - a.OH
	twice := a.H + a.OH + math.Abs(m.Strong) + 2*m.Inert
	for _, f := range m.Families {
		x := f.Fractions(ph, ionic)
		for i := range x {
			x[i] *= f.Conc
			z := float64(f.Charge - i)
			a.Charge += float64(z * x[i])
			twice += float64(z * z * x[i])
		}
		a.Forms = append(a.Forms, x)
	}
	a.Ionic = twice / 2
	return a
}

// solve halves the range of the pH until no number is left between its ends. The sum of the charges falls with the pH.
func (m Mix) solve(ionic float64) Answer {
	lo, hi := -10.0, 30.0
	for {
		mid := (lo + hi) / 2
		if mid <= lo || mid >= hi {
			break
		}
		if m.at(mid, ionic).Charge > 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	a, b := m.at(lo, ionic), m.at(hi, ionic)
	if math.Abs(b.Charge) < math.Abs(a.Charge) {
		return b
	}
	return a
}

// Solve gives the pH and the species.
func (m Mix) Solve() (Answer, error) {
	if err := m.check(); err != nil {
		return Answer{}, err
	}
	a := m.solve(0)
	if !m.Activity {
		return a, nil
	}
	for range 500 {
		b := m.solve(a.Ionic)
		if math.Abs(b.Ionic-a.Ionic) <= 1e-12*b.Ionic {
			return b, nil
		}
		a = b
	}
	return Answer{}, errors.New("the ionic strength does not settle")
}

// Short is the short formula for one weak acid, h = sqrt(Ka c), as a pH.
func Short(pk, conc float64) float64 { return (pk - math.Log10(conc)) / 2 }
