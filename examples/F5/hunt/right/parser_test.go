package right

import (
	"fmt"
	"testing"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
	"github.com/tamnd/chemistry3-handbook/examples/F5/near"
)

// region water
func TestWater(t *testing.T) {
	atoms, err := Parse("H2O")
	if err != nil || atoms["H"] != 2 || atoms["O"] != 1 {
		t.Errorf("H2O: got %v and %v, want 2 H and 1 O", atoms, err)
	}
}

// endregion

// region table
func TestAtoms(t *testing.T) {
	cases := []struct {
		text string
		want map[string]int
	}{
		{"C12H22O11", map[string]int{"C": 12, "H": 22, "O": 11}},
		{"Ca(OH)2", map[string]int{"Ca": 1, "O": 2, "H": 2}},
		{"CH3COOH", map[string]int{"C": 2, "H": 4, "O": 2}},
		{"CuSO4·5H2O", map[string]int{"Cu": 1, "S": 1, "O": 9, "H": 10}},
	}
	for _, c := range cases {
		atoms, err := Parse(c.text)
		if err != nil || fmt.Sprint(atoms) != fmt.Sprint(c.want) {
			t.Errorf("%s: got %v and %v, want %v", c.text, atoms, err, c.want)
		}
	}
}

// endregion

// region bad
func TestBad(t *testing.T) {
	for _, text := range []string{"Water", "Ca(OH2"} {
		atoms, err := Parse(text)
		if err == nil {
			t.Errorf("%s: got %v, want an error", text, atoms)
		}
	}
}

// endregion

// region mass
func TestMass(t *testing.T) {
	atoms, err := Parse("C12H22O11")
	if err != nil {
		t.Fatal(err)
	}
	mass, err := formula.Mass(atoms)
	if err != nil || !near.Near(mass, 342.297, 1e-9) {
		t.Errorf("got %.3f g/mol and %v, want 342.297", mass, err)
	}
}

// endregion

// region weak
func TestSalt(t *testing.T) {
	atoms, err := Parse("NaCl")
	if err != nil || len(atoms) != 2 {
		t.Errorf("NaCl: got %v and %v", atoms, err)
	}
}

// endregion

// The short parser must agree with the parser of Chapter 1, which has more messages.
func TestSameAsChapter1(t *testing.T) {
	for _, text := range []string{
		"H2O", "NaCl", "C12H22O11", "Ca(OH)2", "CH3COOH", "CuSO4·5H2O", "Al2(SO4)3", "C8H9NO2",
		"KAl(SO4)2·12H2O", "((CH3)3Si)2O", "CuSO4*5H2O", "Ca(CH3COO)2·10H2O",
		"Water", "Ca(OH2", "", "CaOH)2", "NaCL", "nacl", "H 2",
	} {
		have, err1 := Parse(text)
		want, err2 := formula.Parse(text)
		if (err1 == nil) != (err2 == nil) || fmt.Sprint(have) != fmt.Sprint(want) {
			t.Errorf("%q: got %v and %v, want %v and %v", text, have, err1, want, err2)
		}
	}
}
