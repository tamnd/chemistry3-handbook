package model

import (
	"maps"
	"math"
	"testing"
)

func pattern(t *testing.T, formula string) []Peak {
	t.Helper()
	atoms, err := Parse(formula)
	if err != nil {
		t.Fatal(err)
	}
	p, err := Pattern(atoms, Natural)
	if err != nil {
		t.Fatal(err)
	}
	return p
}

func near(t *testing.T, what string, got, want, tolerance float64) {
	t.Helper()
	if math.Abs(got-want) > tolerance {
		t.Errorf("%s: %.8g, want %.8g", what, got, want)
	}
}

func TestParse(t *testing.T) {
	for formula, want := range map[string]map[string]int{
		"Cl2": {"Cl": 2}, "CHCl3": {"C": 1, "H": 1, "Cl": 3}, "CH3CH2OH": {"C": 2, "H": 6, "O": 1},
		"Ca(OH)2": {"Ca": 1, "O": 2, "H": 2}, "(NH4)2SO4": {"N": 2, "H": 8, "S": 1, "O": 4}, "C(C(CH3)2)3": {"C": 10, "H": 18},
	} {
		if got, err := Parse(formula); err != nil || !maps.Equal(got, want) {
			t.Errorf("%s: %v, %v", formula, got, err)
		}
	}
	for _, formula := range []string{"", "2Cl", "cl2", "Cl0", "Cl02", "Cl-", "(Cl", "Cl)", "()2", "C1001", "(C100)100", "Cl 2"} {
		if got, err := Parse(formula); err == nil {
			t.Errorf("%q gives %v and no error", formula, got)
		}
	}
}

// The table of the plan: 70, 72 and 74 with p^2, 2pq and q^2.
func TestChlorine(t *testing.T) {
	p := pattern(t, "Cl2")
	if len(p) != 3 {
		t.Fatal(p)
	}
	for i, want := range []Peak{{70, 0.575, 69.9377}, {72, 0.367, 71.9348}, {74, 0.059, 73.9318}} {
		if p[i].A != want.A {
			t.Errorf("peak %d at %d", i, p[i].A)
		}
		near(t, "share", p[i].Share, want.Share, 0.0005)
		near(t, "mass", p[i].Mass, want.Mass, 0.0001)
	}
	near(t, "the middle", p[1].Share, 2*0.758*0.242, 1e-15)
}

// The mean of the isotopes is the standard atomic weight. The weights are typed from elements.yaml, with their
// uncertainty, and nothing in the table of isotopes was made from them.
func TestWeights(t *testing.T) {
	weights := map[string][2]float64{
		"H": {1.0080, 0.0002}, "Li": {6.94, 0.06}, "B": {10.81, 0.02}, "C": {12.011, 0.002}, "N": {14.007, 0.001}, "O": {15.999, 0.001},
		"F": {18.998, 0.001}, "Na": {22.990, 0.001}, "Mg": {24.305, 0.002}, "Al": {26.982, 0.001}, "Si": {28.085, 0.001}, "P": {30.974, 0.001},
		"S": {32.06, 0.02}, "Cl": {35.45, 0.01}, "K": {39.098, 0.001}, "Ca": {40.078, 0.004}, "Fe": {55.845, 0.002}, "Cu": {63.546, 0.003},
		"Zn": {65.38, 0.02}, "Br": {79.904, 0.003}, "Ag": {107.87, 0.01}, "Sn": {118.71, 0.01}, "I": {126.90, 0.01},
	}
	if len(weights) != len(Natural) {
		t.Errorf("%d weights and %d elements", len(weights), len(Natural))
	}
	for e, w := range weights {
		near(t, e, Mean(pattern(t, e)), w[0], w[1])
	}
}

// The shares add up to 1, and the mean mass is the sum of the mean masses of the atoms, also for large molecules.
func TestSumAndMean(t *testing.T) {
	for _, formula := range []string{"CHCl3", "C6H12O6", "SnBr4", "C254H377N65O75S6", "C1000H1000"} {
		atoms, _ := Parse(formula)
		p := pattern(t, formula)
		sum, want := 0.0, 0.0
		for i, x := range p {
			sum += x.Share
			if i > 0 && x.A <= p[i-1].A {
				t.Errorf("%s: the peaks are not in order", formula)
			}
		}
		for e, n := range atoms {
			want += float64(n) * Mean(pattern(t, e))
		}
		near(t, formula+", sum", sum, 1, 1e-12)
		near(t, formula+", mean", Mean(p)/want, 1, 1e-12)
	}
}

// Another road: choose an isotope for each atom in every possible way and add up the chances one by one.
func TestEveryChoice(t *testing.T) {
	for _, formula := range []string{"CHCl3", "SnCl2", "BrCl", "SO3", "C2H4Br2"} {
		atoms, _ := Parse(formula)
		var list []string
		for e, n := range atoms {
			for range n {
				list = append(list, e)
			}
		}
		share, mass := map[int]float64{}, map[int]float64{}
		var choose func(i, a int, p, m float64)
		choose = func(i, a int, p, m float64) {
			if i == len(list) {
				share[a] += p
				mass[a] += p * m
				return
			}
			sum := 0.0
			for _, s := range Natural[list[i]] {
				sum += s.Share
			}
			for _, s := range Natural[list[i]] {
				choose(i+1, a+s.A, p*s.Share/sum, m+s.Mass)
			}
		}
		choose(0, 0, 1, 0)
		p := pattern(t, formula)
		if len(p) != len(share) {
			t.Errorf("%s: %d peaks, want %d", formula, len(p), len(share))
		}
		for _, x := range p {
			near(t, formula, x.Share, share[x.A], 1e-14)
			near(t, formula+", mass", x.Mass, mass[x.A]/share[x.A], 1e-9)
		}
	}
}

func TestErrors(t *testing.T) {
	for _, isotopes := range []map[string][]Isotope{{}, {"Cl": {{35, 35, 0}}}, {"Cl": {{35, 35, -1}, {37, 37, 2}}}, {"Cl": {{35, 35, math.NaN()}}}} {
		if _, err := Pattern(map[string]int{"Cl": 2}, isotopes); err == nil {
			t.Errorf("%v: no error", isotopes)
		}
	}
}
