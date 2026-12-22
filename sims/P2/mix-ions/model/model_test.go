package model

import (
	"math"
	"math/rand/v2"
	"os"
	"regexp"
	"slices"
	"strconv"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/P2/balance/model"
)

func near(t *testing.T, what string, got, want, rel float64) {
	t.Helper()
	if math.Abs(got-want) > rel*math.Abs(want) {
		t.Errorf("%s: got %g, want %g", what, got, want)
	}
}

func mix(t *testing.T, a, b Pour, ksp map[string]float64) Result {
	t.Helper()
	r, err := Mix(a, b, ksp)
	if err != nil {
		t.Fatal(err)
	}
	return r
}

// The example of the chapter: 0.250 g of chalk, and the ions that it counts.
func TestChalk(t *testing.T) {
	r := mix(t, Pour{"CaCl2", 50, 0.1}, Pour{"Na2CO3", 25, 0.1}, nil)
	if len(r.Solids) != 1 || r.Solids[0].Name != "CaCO3" || r.Solids[0].Limiting != "CO3^2-" {
		t.Fatal(r.Solids)
	}
	near(t, "grams", r.Solids[0].Mass, 0.250225, 1e-5)
	near(t, "calcium", r.Left["Ca^2+"], 2.5, 1e-5)
	near(t, "chloride", r.Left["Cl-"], 10, 1e-15)
	near(t, "sodium", r.Left["Na+"], 5, 1e-15)
	near(t, "carbonate", r.Left["CO3^2-"]/r.Vol, r.Solids[0].Ksp/(2.5/75), 1e-5)
}

// One to one, the rest is the root of a quadratic equation.
func TestQuadratic(t *testing.T) {
	for _, vb := range []float64{1, 25, 50, 50.001, 74} {
		r := mix(t, Pour{"AgNO3", 50, 0.02}, Pour{"NaCl", vb, 0.02}, nil)
		k, v := r.Solids[0].Ksp, r.Vol
		d := math.Abs(50-vb) * 0.02 / v
		small := 2 * k / (d + math.Sqrt(d*d+4*k))
		got := min(r.Left["Ag+"], r.Left["Cl-"]) / v
		near(t, "the small ion", got, small, 1e-9)
	}
}

// Barium hydroxide with magnesium sulfate: two solids, and next to nothing stays.
func TestTwoSolids(t *testing.T) {
	r := mix(t, Pour{"Ba(OH)2", 50, 0.05}, Pour{"MgSO4", 50, 0.05}, nil)
	if len(r.Solids) != 2 {
		t.Fatal(r.Solids)
	}
	near(t, "magnesium", r.Left["Mg^2+"]/100, math.Cbrt(r.Solids[1].Ksp/4), 1e-9)
	near(t, "hydroxide", r.Left["OH-"], 2*r.Left["Mg^2+"], 1e-12)
	near(t, "barium", r.Left["Ba^2+"]/100, math.Sqrt(r.Solids[0].Ksp), 1e-9)
}

func TestNothing(t *testing.T) {
	for _, p := range [][2]Pour{
		{{"KCl", 50, 1}, {"NaNO3", 50, 1}},          // no pair of the table
		{{"CaCl2", 50, 1}, {"NaCl", 50, 1}},         // an ion in common
		{{"CaCl2", 50, 1e-5}, {"Na2CO3", 50, 1e-5}}, // too thin
		{{"CaCl2", 50, 1}, {"Na2CO3", 0, 1}},        // an empty glass
	} {
		if r := mix(t, p[0], p[1], nil); len(r.Solids) != 0 {
			t.Error(p, r.Solids)
		}
	}
	// A larger product keeps more in the water.
	r := mix(t, Pour{"CaCl2", 50, 0.1}, Pour{"Na2CO3", 25, 0.1}, map[string]float64{"CaCO3": 1})
	if len(r.Solids) != 0 {
		t.Error(r.Solids)
	}
}

// 2000 random mixtures: atoms and charge are the same before and after to 1 part in 10^12, no amount is below zero, the
// product at the end is Ksp, and with no solid it is below.
func TestConserved(t *testing.T) {
	rng := rand.New(rand.NewPCG(2, 2))
	var names []string
	for n := range Salts {
		names = append(names, n)
	}
	slices.Sort(names)
	fell := 0
	for range 2000 {
		pour := func() Pour {
			return Pour{names[rng.IntN(len(names))], 100 * rng.Float64(), math.Pow(10, -6*rng.Float64())}
		}
		a, b := pour(), pour()
		r := mix(t, a, b, nil)
		before, err := Atoms(r.Before, nil)
		if err != nil {
			t.Fatal(err)
		}
		after, err := Atoms(r.Left, r.Solids)
		if err != nil {
			t.Fatal(err)
		}
		all := 0.0
		for _, n := range r.Before {
			all += n
		}
		for e, n := range before {
			if e == "charge" {
				if math.Abs(n) > 1e-12*all || math.Abs(after[e]) > 1e-12*all {
					t.Errorf("%v %v: charge %g and %g", a, b, n, after[e])
				}
				continue
			}
			near(t, e, after[e], n, 1e-12)
		}
		for ion, n := range r.Left {
			if n < 0 {
				t.Errorf("%v %v: %s is %g", a, b, ion, n)
			}
		}
		for _, s := range Solids {
			q := math.Pow(r.Left[s.Plus]/r.Vol, float64(s.P)) * math.Pow(r.Left[s.Minus]/r.Vol, float64(s.Q))
			i := slices.IndexFunc(r.Solids, func(f Fallen) bool { return f.Name == s.Name })
			if i >= 0 {
				fell++
				near(t, s.Name, q, s.Ksp(), 1e-9)
			} else if q > s.Ksp()*(1+1e-12) {
				t.Errorf("%v %v: %s should fall", a, b, s.Name)
			}
		}
	}
	if fell < 100 {
		t.Error("only", fell, "solids in all the mixtures")
	}
}

// The salts are neutral, the Gibbs energies are those of thermo/nbs270.yaml, and the masses fit the elements.
func TestTable(t *testing.T) {
	charge := func(name string) int {
		s, err := model.Parse(name)
		if err != nil {
			t.Fatal(err)
		}
		return s.Charge
	}
	for name, s := range Salts {
		if s.P*charge(s.Plus)+s.Q*charge(s.Minus) != 0 {
			t.Error(name, "has a charge")
		}
	}
	file, err := os.ReadFile("../../../../thermo/nbs270.yaml")
	if err != nil {
		t.Fatal(err)
	}
	table := func(row string) float64 {
		m := regexp.MustCompile(`(?m)^  '?` + regexp.QuoteMeta(row) + `.*dfG: ([-0-9.]+)`).FindSubmatch(file)
		if m == nil {
			t.Fatal("no row", row)
		}
		g, _ := strconv.ParseFloat(string(m[1]), 64)
		return g
	}
	for ion, g := range Ions {
		if got := table(ion + "(aq)"); got != g {
			t.Error(ion, g, got)
		}
	}
	mass := map[string]float64{"H": 1.008, "C": 12.011, "O": 15.999, "Mg": 24.305, "S": 32.06, "Cl": 35.45, "Ca": 40.078, "Ag": 107.8682, "Ba": 137.327}
	for _, s := range Solids {
		row := s.Name + "(cr)"
		if s.Name == "CaCO3" {
			row = `CaCO3(cr, \text{calcite})`
		}
		if got := table(row); got != s.G {
			t.Error(s.Name, s.G, got)
		}
		sp, err := model.Parse(s.Name)
		if err != nil {
			t.Fatal(err)
		}
		m := 0.0
		for e, n := range sp.Atoms {
			m += float64(n) * mass[e]
		}
		near(t, s.Name, s.M, m, 1e-4)
	}
	near(t, "silver chloride", Solids[0].Ksp(), 1.76e-10, 5e-3)
}

func TestErrors(t *testing.T) {
	ok := Pour{"NaCl", 1, 1}
	for _, p := range []Pour{{"XY", 1, 1}, {"KCl", -1, 1}, {"KCl", 1, math.NaN()}} {
		if _, err := Mix(ok, p, nil); err == nil {
			t.Error(p, "gives no error")
		}
	}
	if _, err := Mix(Pour{"NaCl", 0, 1}, Pour{"KCl", 0, 1}, nil); err == nil {
		t.Error("no water gives no error")
	}
	if _, err := Mix(ok, ok, map[string]float64{"AgCl": 0}); err == nil {
		t.Error("a product of zero gives no error")
	}
}
