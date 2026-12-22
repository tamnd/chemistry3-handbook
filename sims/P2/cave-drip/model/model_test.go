package model

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/eq"
)

const air = 4.2e-4 // bar of CO2 outside

func near(t *testing.T, what string, got, want, by float64) {
	t.Helper()
	if !(math.Abs(got-want) <= by) {
		t.Errorf("%s: %.8g, want %.8g within %.2g", what, got, want, by)
	}
}

func must(t *testing.T) func(State, error) State {
	return func(s State, err error) State {
		t.Helper()
		if err != nil {
			t.Fatal(err)
		}
		return s
	}
}

// The database prints log K at 25 °C beside each fit.
func TestConstants(t *testing.T) {
	k := At(25)
	near(t, "water", k.W, -14.00, 0.005)
	near(t, "Henry, for 1 atm", k.H+math.Log10(Atm), -1.468, 0.001)
	near(t, "first step", k.C1, -(16.681 - 10.329), 0.001)
	near(t, "second step", k.C2, -10.329, 0.001)
	near(t, "calcite", k.Sol, -8.480, 0.001)
	if !(At(0).Sol > At(25).Sol && At(25).Sol > At(60).Sol) {
		t.Error("calcite must dissolve less in warm water")
	}
}

// Fresh water on calcite at 25 °C under three pressures of CO2: PHREEQC 2.6 in Table 3-5 of its validation report for the
// U.S. Nuclear Regulatory Commission (ML040780528), beside Table 6.3 of Langmuir (1997), which agrees within 1 percent.
func TestPublished(t *testing.T) {
	w := Water{K: At(25), Activity: true}
	for _, c := range []struct{ log, ph, ca float64 }{{-3.5, 8.29, 19.6}, {-2.5, 7.63, 43.3}, {-1.5, 6.98, 99.1}} {
		s := must(t)(w.Open(math.Pow(10, c.log)))
		near(t, "pH", s.PH, c.ph, 0.01)
		near(t, "calcium over the published value", s.Ca*40078/c.ca, 1, 0.015)
		w := Water{K: At(25)}
		ideal := must(t)(w.Open(math.Pow(10, c.log)))
		t.Logf("%g: %.4f %.2f, ideal %.4f %.2f", c.log, s.PH, s.Ca*40078, ideal.PH, ideal.Ca*40078)
	}
}

// The cave of the chapter: 0.010 bar in the soil, outside air in the cave.
func TestCave(t *testing.T) {
	w := Water{K: At(25)}
	below, above := must(t)(w.Open(0.010)), must(t)(w.Open(air))
	near(t, "pH below", below.PH, 7.3, 0.05)
	near(t, "pH above", above.PH, 8.2, 0.05)
	near(t, "stone, mg/L", Stone(below, above), 90, 1.5)
	between := must(t)(w.Gas(air, below.Ca))
	if !(between.Omega > 5 && between.PH > above.PH) {
		t.Errorf("after the gas has left: pH %g, Omega %g", between.PH, between.Omega)
	}
	// eight times the gas, twice the stone: [Ca++]^3 = K1 Ksp KH p/(4 K2) when hydrogencarbonate carries the charge
	near(t, "cube root", must(t)(w.Open(0.08)).Ca/below.Ca, 2, 0.02)
}

// Random water: the charges close, the gas and the stone are at rest, and closed water gains one carbon with each calcium.
func TestBalance(t *testing.T) {
	r := rand.New(rand.NewPCG(1978, 1))
	for n := range 400 {
		w := Water{K: At(40 * r.Float64()), Activity: n%2 == 0}
		if n%3 == 0 {
			w.Magnesium, w.Salt = 0.002*r.Float64(), 0.05*r.Float64()
		}
		p := math.Pow(10, -4*r.Float64())
		open := must(t)(w.Open(p))
		near(t, "gas", open.Pressure/p, 1, 1e-12)
		gas := must(t)(w.Gas(p, 0))
		closed := must(t)(w.Closed(gas.Carbon()))
		near(t, "carbon", (closed.Carbon()-gas.Carbon())/closed.Ca, 1, 1e-9)
		for _, s := range []State{open, closed} {
			near(t, "stone", s.Omega, 1, 1e-9)
			near(t, "charge", s.Charge/s.HCO3, 0, 1e-12)
		}
		if closed.Ca >= open.Ca {
			t.Errorf("p = %g: water without gas dissolved more", p)
		}
		same := must(t)(w.Gas(p, open.Ca))
		near(t, "the same water", same.PH, open.PH, 1e-9)
	}
}

// Another road: chem/eq lets gas, stone and water react in a box with 1e6 mol of air until each quotient is K. It knows
// no balance of charges.
func TestEq(t *testing.T) {
	const total, gases = Atm, 1e6
	for _, celsius := range []float64{5, 25} {
		for _, p := range []float64{air, 0.010, 0.1} {
			w := Water{K: At(celsius)}
			ln := func(x float64) float64 { return math.Ln10 * x }
			m := eq.Mix{ // CO2(g), air, calcite, water, CO2, HCO3-, CO3--, Ca++, H+, OH-
				N:     []float64{gases * p / total, gases * (1 - p/total), 10, 55.5, 0, 0, 0, 0, 0, 0},
				Phase: []eq.Phase{eq.Gas, eq.Gas, eq.Pure, eq.Pure, eq.Solute, eq.Solute, eq.Solute, eq.Solute, eq.Solute, eq.Solute},
				P:     total, V: 1,
			}
			got, err := m.Solve(
				eq.Reaction{Nu: []float64{-1, 0, 0, 0, 1, 0, 0, 0, 0, 0}, LnK: ln(w.K.H)},
				eq.Reaction{Nu: []float64{0, 0, 0, -1, 0, 0, 0, 0, 1, 1}, LnK: ln(w.K.W)},
				eq.Reaction{Nu: []float64{0, 0, 0, -1, -1, 1, 0, 0, 1, 0}, LnK: ln(w.K.C1)},
				eq.Reaction{Nu: []float64{0, 0, 0, 0, 0, -1, 1, 0, 1, 0}, LnK: ln(w.K.C2)},
				eq.Reaction{Nu: []float64{0, 0, -1, 0, 0, 0, 1, 1, 0, 0}, LnK: ln(w.K.Sol)},
			)
			if err != nil {
				t.Fatal(celsius, p, err)
			}
			s := must(t)(w.Open(p))
			near(t, "calcium against chem/eq", got.N[7]/s.Ca, 1, 1e-5)
			near(t, "pH against chem/eq", -math.Log10(got.N[8]), s.PH, 1e-5)
		}
	}
}

func TestBad(t *testing.T) {
	w := Water{K: At(25)}
	for _, p := range []float64{0, -1, math.NaN(), math.Inf(1)} {
		if _, err := w.Open(p); err == nil {
			t.Errorf("open, %g: no error", p)
		}
		if _, err := w.Gas(p, 0); err == nil {
			t.Errorf("gas, %g: no error", p)
		}
	}
	if _, err := w.Closed(-1); err == nil {
		t.Error("closed: no error")
	}
	w.Magnesium = -1
	if _, err := w.Open(1); err == nil {
		t.Error("magnesium: no error")
	}
}
