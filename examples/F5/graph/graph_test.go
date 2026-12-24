package graph

import (
	"bufio"
	"os"
	"slices"
	"strings"
	"testing"
)

// The atoms, bonds and rings were counted a second time by a program in Python, and the formulas are those of structures/.
func TestRead(t *testing.T) {
	for _, c := range []struct {
		line, formula        string
		atoms, bonds, pieces int
		rings                int
	}{
		{"O", "H2O", 1, 0, 1, 0},
		{"CCO", "C2H6O", 3, 2, 1, 0},
		{"COC", "C2H6O", 3, 2, 1, 0},
		{"C1CCCCC1", "C6H12", 6, 6, 1, 1},
		{"c1ccccc1", "C6H6", 6, 6, 1, 1},
		{"C1=CC=CC=C1", "C6H6", 6, 6, 1, 1},
		{"C=1C=CC=CC=1", "C6H6", 6, 6, 1, 1},
		{"c1ccc2ccccc2c1", "C10H8", 10, 11, 1, 2},
		{"CC1CCC(C(C)C)C(O)C1", "C10H20O", 11, 11, 1, 1},
		{"CC(C)C1CCC(C)CC1O", "C10H20O", 11, 11, 1, 1},
		{"C(C(C1C(=C(C(=O)O1)O)O)O)O", "C6H8O6", 12, 12, 1, 1},
		{"Cn1cnc2c1c(=O)n(C)c(=O)n2C", "C8H10N4O2", 14, 15, 1, 2},
		{"OCC1OC(CO)(OC2OC(CO)C(O)C(O)C2O)C(O)C1O", "C12H22O11", 23, 24, 1, 2},
		{"C1C2CC3CC1CC(C2)C3", "C10H16", 10, 12, 1, 3},
		{"CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C", "C27H46O", 28, 31, 1, 4},
		{"CC(C)C#N", "C4H7N", 5, 4, 1, 0},
		{"c1cscn1", "C3H3NS", 5, 5, 1, 1},
		{"CSC", "C2H6S", 3, 2, 1, 0},
		{"CS(=O)C", "C2H6OS", 4, 3, 1, 0},
		{"CS(=O)(=O)C", "C2H6O2S", 5, 4, 1, 0},
		{"ClCCBr", "C2H4BrCl", 4, 3, 1, 0},
		{"OC(=O)CC(O)(C(=O)O)CC(=O)O.O", "C6H10O8", 14, 12, 2, 0},
	} {
		m, err := Read(c.line)
		if err != nil {
			t.Errorf("%s: %v", c.line, err)
			continue
		}
		if f := Formula(m); f != c.formula || len(m.Atoms) != c.atoms || len(m.Bonds) != c.bonds ||
			Pieces(m) != c.pieces || Rings(m) != c.rings {
			t.Errorf("%s: %s, %d atoms, %d bonds, %d pieces, %d rings; want %v",
				c.line, f, len(m.Atoms), len(m.Bonds), Pieces(m), Rings(m), c)
		}
	}
}

func TestFaults(t *testing.T) {
	for line, want := range map[string]string{
		"":             `the line is empty; write one like CCO`,
		"CC[OH2+]":     `position 3: found "["; this reader has no square brackets, so it reads no charges and no hands`,
		"C1CC(C":       `position 5: this bracket is never closed`,
		"C1CCC":        `position 2: the ring number 1 waits here for a second 1, and none comes`,
		"C1CC2CC1C":    `position 5: the ring number 2 waits here for a second 2, and none comes`,
		"CC)C":         `position 3: found ")", but no bracket is open`,
		"C()C":         `position 3: found ")", but nothing stands in this bracket`,
		"(C)C":         `position 1: found "(", but no atom stands before it`,
		"C((C))C":      `position 3: found "(", but no atom stands before it`,
		"=CC":          `position 1: found "=", but no atom stands before it`,
		"C==C":         `position 3: found "=", but no atom stands before it`,
		"C=(O)C":       `position 3: found "("; an atom or a ring number must follow the bond sign`,
		"CC=":          `position 3: the line ends behind this bond sign, and an atom must follow it`,
		"C(C)1CC1":     `position 5: found the ring number 1; it stands directly behind its atom`,
		"1CC1":         `position 1: found the ring number 1; it stands directly behind its atom`,
		"C%10CC%10":    `position 2: found "%"; this reader has the ring numbers 1 to 9`,
		"CXC":          `position 2: found "X"; it is no letter and no sign that this reader knows`,
		"HOH":          `position 1: found "H"; a hydrogen is not written; the program fills it in`,
		"C-C":          `position 2: found "-"; a single bond and a bond of a flat ring have no sign here`,
		"CC.":          `position 3: the line ends here, but a piece must follow the dot`,
		"C(C.C)":       `position 4: found "."; a dot stands between two pieces, outside of all brackets`,
		"C11":          `position 1: this atom would be joined to itself`,
		"C1C1":         `positions 1 and 3: these two atoms are joined twice; a double bond has the sign =`,
		"CC(C)(C)(C)":  ``,
		"CC(C)(C)(C)C": `position 2: this C has 5 bonds, more than C has in most molecules`,
		"CO(C)C":       `position 2: this O has 3 bonds, more than O has in most molecules`,
		"CN(=O)=O":     `position 2: this N has 5 bonds, more than N has in most molecules`,
	} {
		m, err := Read(line)
		if want == "" {
			if err != nil {
				t.Errorf("%q: %v", line, err)
			}
			continue
		}
		if err == nil {
			t.Errorf("%q was read as %v", line, m)
		} else if err.Error() != want {
			t.Errorf("%q:\n got %s\nwant %s", line, err, want)
		}
		if len(m.Atoms) > 0 {
			t.Errorf("%q gives atoms after an error", line)
		}
	}
}

// Another order of the same line must not change what does not depend on the numbers.
func TestOrder(t *testing.T) {
	for _, pair := range [][2]string{
		{"CC1CCC(C(C)C)C(O)C1", "CC(C)C1CCC(C)CC1O"},
		{"CCO", "C(O)C"},
		{"CC(=O)Oc1ccccc1C(=O)O", "OC(=O)c1ccccc1OC(C)=O"},
	} {
		a, errA := Read(pair[0])
		b, errB := Read(pair[1])
		if errA != nil || errB != nil {
			t.Fatal(errA, errB)
		}
		if Formula(a) != Formula(b) || Rings(a) != Rings(b) || Differ(a, b, 12) {
			t.Error(pair, "are one molecule, and the program finds a difference")
		}
	}
}

// Decalin and two rings of five are two molecules, and no number of rounds parts them. The bonds in rings do.
func TestRoundsCannotPart(t *testing.T) {
	a, _ := Read("C1CCC2CCCCC2C1")
	b, _ := Read("C1CCCC1C1CCCC1")
	if Formula(a) != "C10H18" || Formula(b) != "C10H18" || Rings(a) != 2 || Rings(b) != 2 || Differ(a, b, 30) {
		t.Error("the two should look the same to the rounds")
	}
	if n, k := inRings(a), inRings(b); n != 11 || k != 10 {
		t.Error("bonds in rings:", n, k)
	}
	c, _ := Read("CCO")
	d, _ := Read("COC")
	if !Differ(c, d, 0) {
		t.Error("ethanol and dimethyl ether differ before the first round")
	}
}

func inRings(m Molecule) int {
	n := 0
	for _, yes := range InRing(m) {
		if yes {
			n++
		}
	}
	return n
}

// The methyl groups of cholesterol: atoms 1, 3 and 8 of the chain, and the last two on the rings.
func TestCholesterol(t *testing.T) {
	m, err := Read("CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C")
	if err != nil {
		t.Fatal(err)
	}
	numbers := First(m)
	ends := []int{0, 2, 7, 26, 27}
	for _, i := range ends {
		if numbers[i] != 1 || m.Atoms[i].Hydrogens != 3 {
			t.Error("atom", i+1, "is no methyl group")
		}
	}
	numbers = Round(m, numbers)
	if numbers[0] != 3 || numbers[2] != 3 || numbers[7] != 3 || numbers[26] != 4 || numbers[27] != 4 {
		t.Error("after one round:", numbers)
	}
	for range 25 {
		numbers = Round(m, numbers)
		if numbers[0] != numbers[2] {
			t.Error("the two ends of the chain have two numbers")
		}
	}
	if n := inRings(m); n != 20 {
		t.Error("bonds in rings:", n)
	}
}

func TestInRing(t *testing.T) {
	m, _ := Read("CC1CC1")
	if in := InRing(m); !slices.Equal(in, []bool{false, true, true, true}) {
		t.Error(in)
	}
}

// Two of the fifty lines are wrong: one cannot be read, and one has another formula than its record.
func TestFiftyLines(t *testing.T) {
	file, err := os.Open("../data/11-fifty-lines.txt")
	if err != nil {
		t.Fatal(err)
	}
	defer file.Close()
	good, refused, other := 0, []string{}, []string{}
	for lines := bufio.NewScanner(file); lines.Scan(); {
		f := strings.Fields(lines.Text())
		if len(f) != 3 {
			continue
		}
		m, err := Read(f[2])
		switch {
		case err != nil:
			refused = append(refused, f[0])
		case Formula(m) != f[1]:
			other = append(other, f[0]+" "+Formula(m))
		default:
			good++
		}
	}
	if good != 48 || !slices.Equal(refused, []string{"carvone"}) || !slices.Equal(other, []string{"ibuprofen C12H16O2"}) {
		t.Error(good, refused, other)
	}
}
