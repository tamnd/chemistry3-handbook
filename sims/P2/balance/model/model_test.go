package model

import (
	"fmt"
	"math/big"
	"math/rand/v2"
	"slices"
	"strings"
	"testing"
)

// Twenty-four equations with one free number. Reactants have a minus. The numbers are from counting by hand.
var known = []struct {
	names string
	want  []int64
}{
	{"C2H5OH O2 CO2 H2O", []int64{-1, -3, 2, 3}},
	{"H2 O2 H2O", []int64{-2, -1, 2}},
	{"NaHCO3 C6H8O7 Na3C6H5O7 CO2 H2O", []int64{-3, -1, 1, 3, 3}},
	{"C6H8O7 HCO3- C6H5O7^3- CO2 H2O", []int64{-1, -3, 1, 3, 3}},
	{"Cu Ag+ Cu^2+ Ag", []int64{-1, -2, 1, 2}},
	{"Al Ag+ Al^3+ Ag", []int64{-1, -3, 1, 3}},
	{"Fe^3+ Cu Fe^2+ Cu^2+", []int64{-2, -1, 2, 1}},
	{"CH4 O2 CO2 H2O", []int64{-1, -2, 1, 2}},
	{"C4H10 O2 CO2 H2O", []int64{-2, -13, 8, 10}},
	{"C8H18 O2 CO2 H2O", []int64{-2, -25, 16, 18}},
	{"C6H12O6 O2 CO2 H2O", []int64{-1, -6, 6, 6}},
	{"N2 H2 NH3", []int64{-1, -3, 2}},
	{"NH3 O2 NO H2O", []int64{-4, -5, 4, 6}},
	{"Fe2O3 CO Fe CO2", []int64{-1, -3, 2, 3}},
	{"KClO3 KCl O2", []int64{-2, 2, 3}},
	{"MnO4- Fe^2+ H+ Mn^2+ Fe^3+ H2O", []int64{-1, -5, -8, 1, 5, 4}},
	{"Cr2O7^2- C2H5OH H+ Cr^3+ CO2 H2O", []int64{-2, -1, -16, 4, 2, 11}},
	{"Al OH- H2O Al(OH)4- H2", []int64{-2, -2, -6, 2, 3}},
	{"K4Fe(CN)6 H2SO4 H2O K2SO4 FeSO4 (NH4)2SO4 CO", []int64{-1, -6, -6, 2, 1, 3, 6}},
	{"MnO4- H+ e- Mn^2+ H2O", []int64{-1, -8, -5, 1, 4}},
	// Chapter 3 of F1. The lime kiln has three substances and three elements, and still one free number.
	{"C3H8 O2 CO2 H2O", []int64{-1, -5, 3, 4}},
	{"CaCO3 CaO CO2", []int64{-1, 1, 1}},
	{"H2O2 O2 H+ e-", []int64{-1, 1, 2, 2}},
	{"[Cr(N2H4CO)6]4[Cr(CN)6]3 KMnO4 H2SO4 K2Cr2O7 MnSO4 CO2 KNO3 K2SO4 H2O", []int64{-10, -1176, -1399, 35, 1176, 420, 660, 223, 1879}},
}

func ints(v []*big.Int) []int64 {
	out := make([]int64, len(v))
	for i, x := range v {
		out[i] = x.Int64()
	}
	return out
}

func zero(t *testing.T, a [][]int64, v []*big.Int) {
	t.Helper()
	for i, r := range a {
		sum := new(big.Int)
		for j, x := range r {
			sum.Add(sum, new(big.Int).Mul(big.NewInt(x), v[j]))
		}
		if sum.Sign() != 0 {
			t.Errorf("row %d gives %s and not 0", i, sum)
		}
	}
}

func TestKnownEquations(t *testing.T) {
	for _, k := range known {
		_, a, basis, err := Balance(strings.Fields(k.names))
		if err != nil {
			t.Fatal(err)
		}
		if len(basis) != 1 {
			t.Errorf("%s: %d free numbers, want 1", k.names, len(basis))
			continue
		}
		zero(t, a, basis[0])
		if got := ints(basis[0]); !slices.Equal(got, k.want) {
			t.Errorf("%s: %v, want %v", k.names, got, k.want)
		}
	}
}

// Each substance of carbon, hydrogen and oxygen burns with one free number: C_n H_m O_k with n + m/4 - k/2 molecules of
// O2. These are 505 equations.
func TestFlames(t *testing.T) {
	count := 0
	for n := int64(1); n <= 10; n++ {
		for m := int64(2); m <= 2*n+2; m += 2 {
			for k := int64(0); k <= n; k++ {
				fuel := fmt.Sprintf("C%dH%d", n, m)
				if k > 0 {
					fuel += fmt.Sprintf("O%d", k)
				}
				want := []*big.Int{big.NewInt(-4), big.NewInt(-(4*n + m - 2*k)), big.NewInt(4 * n), big.NewInt(2 * m)}
				f := content(want)
				for _, x := range want {
					x.Quo(x, f)
				}
				_, _, basis, err := Balance([]string{fuel, "O2", "CO2", "H2O"})
				if err != nil || len(basis) != 1 || !slices.Equal(ints(basis[0]), ints(want)) {
					t.Fatalf("%s: %v %v, want %v", fuel, basis, err, want)
				}
				count++
			}
		}
	}
	if count != 505 {
		t.Errorf("%d equations", count)
	}
}

// Carbon with oxygen, permanganate with peroxide, steam with methane, and copper with nitric acid have two free numbers
// each. A line without the water has none.
func TestTwoFreeNumbersAndNone(t *testing.T) {
	for _, k := range []struct {
		names string
		free  int
		in    [][]int64 // balanced equations that must be sums of multiples of the basis
	}{
		{"C O2 CO CO2", 2, [][]int64{{-2, -1, 2, 0}, {-1, -1, 0, 1}, {-3, -2, 2, 1}, {-4, -3, 2, 2}}},
		{"MnO4- H2O2 H+ Mn^2+ O2 H2O", 2, [][]int64{{-2, -5, -6, 2, 5, 8}, {-2, -1, -6, 2, 3, 4}, {0, -2, 0, 0, 1, 2}}},
		{"KMnO4 H2O2 H2SO4 K2SO4 MnSO4 O2 H2O", 2, [][]int64{
			{-2, -1, -3, 1, 2, 3, 4}, {-2, -3, -3, 1, 2, 4, 6}, {-2, -5, -3, 1, 2, 5, 8}, {-2, -7, -3, 1, 2, 6, 10},
			{-2, -101, -3, 1, 2, 53, 104}}},
		{"CH4 H2O CO CO2 H2", 2, [][]int64{{-1, -1, 1, 0, 3}, {0, -1, -1, 1, 1}, {-1, -2, 0, 1, 4}}},
		{"Cu H+ NO3- Cu^2+ NO NO2 H2O", 2, [][]int64{{-1, -4, -2, 1, 0, 2, 2}, {-3, -8, -2, 3, 2, 0, 4}, {-2, -6, -2, 2, 1, 1, 3}}},
		{"C2H5OH O2 CO2", 0, nil},
	} {
		names := strings.Fields(k.names)
		_, a, basis, err := Balance(names)
		if err != nil {
			t.Fatal(err)
		}
		if len(basis) != k.free {
			t.Fatalf("%s: %d free numbers, want %d", k.names, len(basis), k.free)
		}
		for _, v := range basis {
			zero(t, a, v)
		}
		for _, e := range k.in {
			// With e as one more substance on trial the rank must not grow.
			rows := [][]int64{e}
			for _, v := range basis {
				rows = append(rows, ints(v))
			}
			if _, p, _ := Reduce(rows); len(p) != k.free {
				t.Errorf("%s: %v is not in the solutions", k.names, e)
			}
		}
	}
}

// For random matrices the pivots and the free columns add up to all the columns, each solution gives zero, and it has no
// common factor.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 1))
	for range 2000 {
		a := make([][]int64, 1+r.IntN(5))
		n := 1 + r.IntN(7)
		for i := range a {
			for range n {
				a[i] = append(a[i], int64(r.IntN(13)-4))
			}
		}
		_, p, _ := Reduce(a)
		basis := Kernel(a)
		if len(p)+len(basis) != n {
			t.Fatalf("%v: %d pivots and %d solutions for %d columns", a, len(p), len(basis), n)
		}
		for _, v := range basis {
			zero(t, a, v)
			if content(v).Cmp(big.NewInt(1)) != 0 {
				t.Fatalf("%v: the solution %v has a common factor", a, v)
			}
		}
	}
}

func TestParse(t *testing.T) {
	s, err := Parse("Al2(SO4)3")
	if err != nil || s.Atoms["Al"] != 2 || s.Atoms["S"] != 3 || s.Atoms["O"] != 12 || s.Charge != 0 {
		t.Errorf("Al2(SO4)3: %v %v", s, err)
	}
	if s, err := Parse("C6H5O7^3-"); err != nil || s.Charge != -3 || s.Atoms["H"] != 5 {
		t.Errorf("citrate: %v %v", s, err)
	}
	if s, err := Parse("[Cr(N2H4CO)6]4[Cr(CN)6]3"); err != nil || s.Atoms["Cr"] != 7 || s.Atoms["N"] != 66 || s.Atoms["H"] != 96 || s.Atoms["C"] != 42 || s.Atoms["O"] != 24 {
		t.Errorf("the long formula: %v %v", s, err)
	}
	for _, b := range []string{"", "h2O", "H2O)", "(H2O", "H0", "Cu^2", "Cu^", "Cu^+2", "H 2", "()2", "+", "[H2O)", "(H2O]", "[(H2O])", "[]2"} {
		if s, err := Parse(b); err == nil {
			t.Errorf("%q gives %v and no error", b, s)
		}
	}
}
