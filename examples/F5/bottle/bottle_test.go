package bottle

import (
	"math"
	"strings"
	"testing"
)

// well is what the water of the well holds, in mol/L.
func well() map[string]float64 {
	return map[string]float64{"H+": 4.7e-3, "Ca+2": 2e-3, "CO3-2": 4.2e-3, "PO4-3": 0.1e-3, "NH3": 0.2e-3}
}

func close(got, want, share float64) bool {
	return math.Abs(got-want) <= share*math.Abs(want)
}

// The answers come from a program in Python with numpy, and those of the lemon from Chapter 13 of
// Mathematics for Chemists, where the charge balance is halved.
func TestPH(t *testing.T) {
	phosphate := Only(Well(), []string{"H+", "PO4-3"})
	cases := []struct {
		name    string
		species []Species
		totals  map[string]float64
		pH      float64
		digits  float64
	}{
		{"water", Only(Well(), []string{"H+"}), map[string]float64{"H+": 0}, 7, 1e-6},
		{"acetic acid", Acid(), map[string]float64{"H+": 0.1, "Ac-": 0.1}, 2.8813, 1e-4},
		{"equal phosphates", phosphate, map[string]float64{"H+": 0.075, "PO4-3": 0.05}, 7.207, 1e-3},
		{"acid phosphate", phosphate, map[string]float64{"H+": 0.10, "PO4-3": 0.05}, 4.715, 1e-3},
		{"sodium phosphate", phosphate, map[string]float64{"H+": 0.05, "PO4-3": 0.05}, 9.70, 1e-2},
		{"phosphoric acid", phosphate, map[string]float64{"H+": 0.15, "PO4-3": 0.05}, 1.81, 1e-2},
		{"well", Well(), well(), 7.601, 1e-3},
		{"lemon", Lemon(), map[string]float64{"H+": 0.75, "Cit-3": 0.25}, 1.79, 1e-2},
		{"lemon with two sodium", Lemon(), map[string]float64{"H+": 0.25, "Cit-3": 0.25}, 5.03, 1e-2},
		{"lemon with three sodium", Lemon(), map[string]float64{"H+": 0, "Cit-3": 0.25}, 9.54, 1e-2},
	}
	for _, c := range cases {
		r, err := Solve(c.species, c.totals)
		if err != nil {
			t.Errorf("%s: %v", c.name, err)
			continue
		}
		if math.Abs(r.PH()-c.pH) > c.digits {
			t.Errorf("%s: pH %.4f, want %.4f", c.name, r.PH(), c.pH)
		}
	}
}

func TestWell(t *testing.T) {
	r, err := Solve(Well(), well())
	if err != nil {
		t.Fatal(err)
	}
	want := map[string]float64{ // mmol/L, from the program in Python
		"H+": 2.505e-5, "OH-": 3.992e-4, "Ca+2": 1.8448, "CO3-2": 0.007227, "HCO3-": 3.8619, "CO2": 0.21760,
		"PO4-3": 7.451e-7, "HPO4-2": 0.041408, "H2PO4-": 0.016708, "H3PO4": 6.163e-8, "NH3": 0.0043710,
		"NH4+": 0.19563, "CaHCO3+": 0.090941, "CaCO3": 0.022331, "CaHPO4": 0.041883,
	}
	for name, amount := range want {
		if !close(1000*r.Amounts[name], amount, 2e-4) {
			t.Errorf("%s: %.5g mmol/L, want %.5g", name, 1000*r.Amounts[name], amount)
		}
	}
	if r.Steps() != 14 {
		t.Errorf("%d steps, want 14", r.Steps())
	}
	if got := Strength(Well(), r.Amounts); !close(got, 5.87e-3, 1e-3) {
		t.Errorf("strength %.4g", got)
	}
}

func TestSalt(t *testing.T) {
	r, err := SolveWithSalt(Well(), well())
	if err != nil {
		t.Fatal(err)
	}
	bound := 1 - r.Amounts["Ca+2"]/2e-3
	if math.Abs(r.PH()-7.584) > 1e-3 || math.Abs(bound-0.0556) > 1e-4 {
		t.Errorf("pH %.4f and bound %.4f, want 7.584 and 0.0556", r.PH(), bound)
	}
}

// What must stay the same: the totals come back, and the charge of the bottle is the charge of the recipe.
func TestNothingIsLost(t *testing.T) {
	for _, recipe := range []map[string]float64{
		{"Ca+2": 2e-3, "HCO3-": 4e-3, "CO2": 2e-4, "NH4+": 2e-4, "HPO4-2": 1e-4},
		{"Ca+2": 1e-3, "OH-": 5e-2, "CO3-2": 1e-3, "NH3": 1e-6, "PO4-3": 1e-5},
		{"Ca+2": 1e-6, "CO2": 3e-2, "H+": 1e-1, "NH4+": 1e-1, "H3PO4": 1e-2},
	} {
		totals, err := Totals(Well(), recipe)
		if err != nil {
			t.Fatal(err)
		}
		r, err := Solve(Well(), totals)
		if err != nil {
			t.Errorf("%v: %v", recipe, err)
			continue
		}
		again, err := Totals(Well(), r.Amounts)
		if err != nil {
			t.Fatal(err)
		}
		for stone, total := range totals {
			if math.Abs(again[stone]-total) > 1e-8*0.2 {
				t.Errorf("%s: put in %g, found %g", stone, total, again[stone])
			}
		}
		if put, found := Charge(Well(), recipe), Charge(Well(), r.Amounts); math.Abs(put-found) > 1e-8 {
			t.Errorf("charge put in %g, found %g", put, found)
		}
		for name, amount := range r.Amounts {
			if !(amount > 0) {
				t.Errorf("%s: %g", name, amount)
			}
		}
	}
}

// Other stones describe the same water: here HCO3- and HPO4-2 in place of CO3-2 and PO4-3.
func TestOtherStones(t *testing.T) {
	list := []Species{
		{"H+", 0, 1, Parts{"H+": 1}},
		{"HCO3-", 0, -1, Parts{"HCO3-": 1}},
		{"OH-", -14, -1, Parts{"H+": -1}},
		{"CO3-2", -10.329, -2, Parts{"HCO3-": 1, "H+": -1}},
		{"CO2", 6.352, 0, Parts{"HCO3-": 1, "H+": 1}},
	}
	old := Only(Well(), []string{"H+", "CO3-2"})
	recipe := map[string]float64{"HCO3-": 4e-3, "CO2": 2e-4}
	for _, stones := range [][]Species{old, list} {
		totals, err := Totals(stones, recipe)
		if err != nil {
			t.Fatal(err)
		}
		r, err := Solve(stones, totals)
		if err != nil {
			t.Fatal(err)
		}
		if !close(r.Amounts["CO3-2"], 8.027e-6, 1e-3) || math.Abs(r.PH()-7.6333) > 1e-4 {
			t.Errorf("pH %.4f, CO3-2 %.4g", r.PH(), r.Amounts["CO3-2"])
		}
	}
}

func TestFirstStep(t *testing.T) {
	plain, logs, err := FirstStep(Well(), well())
	if err != nil {
		t.Fatal(err)
	}
	want := []float64{1.037e-7, 1.52e-4, 1.60e-6, -9.03e-9, 1.11e-6}
	for j := range want {
		if !close(plain[j], want[j], 5e-3) {
			t.Errorf("stone %d: %.4g, want %.4g", j+1, plain[j], want[j])
		}
		if logs[j] <= 0 || logs[j] > 1.0001e-6 {
			t.Errorf("stone %d: %.4g is not within one power of ten", j+1, logs[j])
		}
	}
}

func TestMessages(t *testing.T) {
	bad := func(s Species) []Species { return append(Well(), s) }
	more := well()
	more["Mg+2"] = 1e-3
	less := well()
	delete(less, "NH3")
	none := well()
	none["Ca+2"] = 0
	below := well()
	below["Ca+2"] = -1e-3
	typo := Well()
	typo[8].Charge = -1
	cases := []struct {
		name    string
		species []Species
		totals  map[string]float64
		want    string
	}{
		{"typo", typo, well(), "row 9, HPO4-2: its charge is -1, and its parts together have -2"},
		{"wrong charge", bad(Species{"CaOH+", -12.78, 2, Parts{"Ca+2": 1, "H+": -1}}), well(), "row 16, CaOH+: its charge is +2, and its parts together have +1"},
		{"unknown stone", bad(Species{"MgOH+", -11.44, 1, Parts{"Mg+2": 1, "H+": -1}}), well(), "row 16, MgOH+: a part of it is no building stone; the stones are H+, Ca+2, CO3-2, PO4-3, NH3"},
		{"twice", bad(Species{"CO2", 16.681, 0, Parts{"H+": 2, "CO3-2": 1}}), well(), "row 16: CO2 stands in the list twice"},
		{"stone with a constant", bad(Species{"Na+", 3, 1, Parts{"Na+": 1}}), well(), "Na+ is a building stone and has lg K = 3; expected 0"},
		{"no constant", bad(Species{"CaOH+", math.NaN(), 1, Parts{"Ca+2": 1, "H+": -1}}), well(), "row 16, CaOH+: found lg K = NaN; expected a number between -200 and 200"},
		{"no stone", nil, well(), "found no building stone in 0 species; a stone is a species made of one of itself"},
		{"extra total", Well(), more, "found a total for Mg+2; the stones are H+, Ca+2, CO3-2, PO4-3, NH3"},
		{"no total", Well(), less, "found no total for NH3"},
		{"zero", Well(), none, "the total of Ca+2 is 0; take the species with Ca+2 out of the list"},
		{"below zero", Well(), below, "the total of Ca+2 is -0.001 mol/L, but no species lacks a Ca+2"},
		{"not a number", Well(), map[string]float64{"H+": math.NaN()}, "the total of H+ is NaN; expected a number"},
	}
	for _, c := range cases {
		r, err := Solve(c.species, c.totals)
		if err == nil || err.Error() != c.want {
			t.Errorf("%s: %v, want %s", c.name, err, c.want)
		}
		if len(r.Amounts) > 0 {
			t.Errorf("%s: a result came with the error", c.name)
		}
	}
	if _, err := Totals(Well(), map[string]float64{"Mg+2": 1}); err == nil || !strings.HasPrefix(err.Error(), "the recipe has Mg+2; the list has only H+, Ca+2") {
		t.Errorf("recipe: %v", err)
	}
}

// Many bottles from 1e-8 to 1 mol/L: each must have an answer.
func TestManyBottles(t *testing.T) {
	for ca := -8.0; ca <= 0; ca += 2 {
		for co := -8.0; co <= 0; co += 2 {
			for h := -1.0; h <= 1; h += 0.5 {
				totals := map[string]float64{
					"H+": h, "Ca+2": math.Pow(10, ca), "CO3-2": math.Pow(10, co), "PO4-3": 1e-4, "NH3": 1e-3,
				}
				if _, err := Solve(Well(), totals); err != nil {
					t.Errorf("Ca %g, CO3 %g, H %g: %v", ca, co, h, err)
				}
			}
		}
	}
}
