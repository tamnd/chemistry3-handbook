package formula

import (
	"math"
	"os"
	"regexp"
	"strconv"
	"strings"
	"testing"
)

// The masses are those of Table C of the plan. A second program, in Python, gave the same.
func TestMass(t *testing.T) {
	for _, c := range []struct {
		text  string
		signs int
		atoms int
		want  float64
	}{
		{"H2O", 3, 3, 18.015},
		{"NaCl", 4, 2, 58.44},
		{"CO2", 3, 3, 44.009},
		{"C12H22O11", 9, 45, 342.297},
		{"CH3COOH", 7, 8, 60.052},
		{"Ca(OH)2", 7, 5, 74.092},
		{"Al2(SO4)3", 9, 17, 342.132},
		{"CuSO4·5H2O", 10, 21, 249.677},
		{"CuSO4*5H2O", 10, 21, 249.677},
		{"CuSO4·H2O", 9, 9, 177.617},
		{"KAl(SO4)2·12H2O", 15, 48, 474.372},
		{"CO", 2, 2, 28.010},
		{"Co", 2, 1, 58.933},
		{"((CH3)3Si)2O", 12, 27, 162.379},
		{"(NH4)2SO4", 9, 15, 132.134},
		{"Al(OH)3", 7, 7, 78.003},
		{"He(LiNe)2", 9, 5, 58.2426},
	} {
		if n := len([]rune(c.text)); n != c.signs {
			t.Errorf("%s has %d characters, want %d", c.text, n, c.signs)
		}
		atoms, err := Parse(c.text)
		if err != nil {
			t.Errorf("%s: %v", c.text, err)
			continue
		}
		n := 0
		for _, count := range atoms {
			n += count
		}
		mass, err := Mass(atoms)
		if err != nil || n != c.atoms || math.Abs(mass-c.want) > 1e-6 {
			t.Errorf("%s: %d atoms, %.4f g/mol, %v; want %d and %.4f", c.text, n, mass, err, c.atoms, c.want)
		}
	}
}

func TestAlum(t *testing.T) {
	atoms, err := Parse("KAl(SO4)2·12H2O")
	want := map[string]int{"K": 1, "Al": 1, "S": 2, "O": 20, "H": 24}
	if err != nil || len(atoms) != len(want) {
		t.Fatal(atoms, err)
	}
	for name, n := range want {
		if atoms[name] != n {
			t.Errorf("%s: %d, want %d", name, atoms[name], n)
		}
	}
}

func TestFaults(t *testing.T) {
	for text, want := range map[string]string{
		"":                  `the formula is empty; write one like H2O`,
		"Water":             `position 1: found "Wa", which is no element`,
		"NaCL":              `position 4: found "L", which is no element; did you mean "NaCl"?`,
		"MgCL2":             `position 4: found "L", which is no element; did you mean "MgCl2"?`,
		"Nacl":              `position 3: found "c"; a symbol begins with a capital; did you mean "NaCl"?`,
		"nacl":              `position 1: found "n"; a symbol begins with a capital`,
		"NaOh":              `position 3: found "Oh", which is no element; did you mean "NaOH"?`,
		"h2o":               `position 1: found "h"; a symbol begins with a capital; did you mean "H2o"?`,
		"Ca(OH2":            `position 3: this bracket is never closed`,
		"CaOH)2":            `position 5: found ")", but no bracket is open`,
		"Ca()2":             `position 4: found ")", but nothing stands in this bracket`,
		"NaHC03":            `position 5: found a number that begins with 0; a count begins with 1 to 9`,
		"2H2O":              `position 1: found "2"; a number stands behind a symbol, behind a bracket or behind the dot`,
		"Ca(2OH)":           `position 4: found "2"; a number stands behind a symbol, behind a bracket or behind the dot`,
		"H1234567":          `position 2: found a number with 7 digits; at most 6 are read`,
		"CuSO4·":            `position 6: the formula ends here, but a group of atoms must follow the dot`,
		"CuSO4·5":           `position 7: the formula ends here, but a group of atoms must follow the dot`,
		"·5H2O":             `position 1: found "·"; a dot stands between two groups, and each bracket is closed before it`,
		"CuSO4··H2O":        `position 7: found "·"; a dot stands between two groups, and each bracket is closed before it`,
		"Ca(OH·H2O)":        `position 6: found "·"; a dot stands between two groups, and each bracket is closed before it`,
		"H₂O":               `position 2: found "₂"; write the small figure as a plain 2`,
		"CuSO4•5H2O":        `position 6: found "•"; this looks like the dot of a hydrate and is another sign; write · or *`,
		"[Co(NH3)6]Cl3":     `position 1: found "["; only round brackets are read`,
		"SO4-2":             `position 4: found "-"; charges are not read`,
		"H2 O":              `position 3: found " "; a formula has capitals, small letters, digits, ( ) and the dot ·`,
		"((H999999)999999)": `H counts to 1000000000000 atoms or more, and this program stops there`,
	} {
		atoms, err := Parse(text)
		if err == nil {
			t.Errorf("%q was read as %v", text, atoms)
		} else if text != "((H999999)999999)" && err.Error() != want {
			t.Errorf("%q:\n got %s\nwant %s", text, err, want)
		}
	}
	atoms, err := Parse("(((H999999)999999)999999)999999·999999H")
	if err == nil {
		t.Error("a number that is too large was read as", atoms)
	}
}

func TestMassOfWhatHasNone(t *testing.T) {
	for _, atoms := range []map[string]int{{"Xx": 1}, {"Tc": 1}} {
		if m, err := Mass(atoms); err == nil {
			t.Errorf("%v weighs %v", atoms, m)
		}
	}
}

func TestCut(t *testing.T) {
	for text, want := range map[string]string{
		"C12H22O11":  "C 12 H 22 O 11",
		"Ca(OH)2":    "Ca ( O H ) 2",
		"C8H9NO2":    "C 8 H 9 N O 2",
		"CuSO4·5H2O": "Cu S O 4 · 5 H 2 O",
	} {
		if got := strings.Join(Cut(text), " "); got != want {
			t.Errorf("%s: %s, want %s", text, got, want)
		}
	}
}

// Each mass and each symbol is the one of elements.yaml.
func TestElements(t *testing.T) {
	body, err := os.ReadFile("../../../elements.yaml")
	if err != nil {
		t.Fatal(err)
	}
	records := strings.Split(string(body), "\n- number: ")[1:]
	if len(records) != 118 || len(Symbols) != 118 || len(weight) != 118 {
		t.Fatal(len(records), len(Symbols), len(weight))
	}
	symbolLine := regexp.MustCompile(`\n  symbol: "?([A-Za-z]+)"?\n`)
	weightLine := regexp.MustCompile(`abridged: "([0-9.]+)"`)
	for i, record := range records {
		name := symbolLine.FindStringSubmatch(record)[1]
		want := 0.0
		if m := weightLine.FindStringSubmatch(record); m != nil {
			want, _ = strconv.ParseFloat(m[1], 64)
		}
		if Symbols[i] != name || weight[name] != want {
			t.Errorf("element %d: %s with %v, want %s with %v", i+1, Symbols[i], weight[name], name, want)
		}
	}
}

// Whatever the text is, the program gives atoms or a message, and it never stops halfway.
func FuzzParse(f *testing.F) {
	for _, text := range []string{"H2O", "Ca(OH)2", "CuSO4·5H2O", "NaCL", "((H", "·", ")(", "Oh", "a"} {
		f.Add(text)
	}
	f.Fuzz(func(t *testing.T, text string) {
		Cut(text)
		atoms, err := Parse(text)
		if err != nil {
			return
		}
		if len(atoms) == 0 {
			t.Errorf("%q was read as no atoms", text)
		}
		for name, n := range atoms {
			if n < 1 || !isElement(name) {
				t.Errorf("%q: %d of %s", text, n, name)
			}
		}
		twice, err := Parse("(" + strings.ReplaceAll(text, "*", "·") + ")2")
		if err == nil && !strings.ContainsRune(text, '·') {
			for name, n := range atoms {
				if twice[name] != 2*n {
					t.Errorf("%q: twice %d of %s is %d", text, n, name, twice[name])
				}
			}
		}
	})
}
