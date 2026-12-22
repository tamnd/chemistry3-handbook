package main

import (
	"slices"
	"strings"
	"testing"
)

// The twelve drawings of the gallery in Section 10.1: no fault, and no charge but the minus of the hydroxide ion.
func TestGallery(t *testing.T) {
	for _, x := range []struct {
		name, drawing string
		electrons     int
		charge        int
	}{
		{"H2", "H:0 H:0 1-2", 2, 0},
		{"F2", "F:6 F:6 1-2", 14, 0},
		{"N2", "N:2 N:2 1#2", 10, 0},
		{"H2O", "O:4 H:0 H:0 1-2 1-3", 8, 0},
		{"NH3", "N:2 H:0 H:0 H:0 1-2 1-3 1-4", 8, 0},
		{"CH4", "C:0 H:0 H:0 H:0 H:0 1-2 1-3 1-4 1-5", 8, 0},
		{"CO2", "O:4 C:0 O:4 1=2 2=3", 16, 0},
		{"HCN", "H:0 C:0 N:2 1-2 2#3", 10, 0},
		{"H2CO", "C:0 O:4 H:0 H:0 1=2 1-3 1-4", 12, 0},
		{"H2O2", "O:4 O:4 H:0 H:0 1-2 1-3 2-4", 14, 0},
		{"C2H4", "C:0 C:0 H:0 H:0 H:0 H:0 1=2 1-3 1-4 2-5 2-6", 12, 0},
		{"OH-", "O:6 H:0 1-2", 8, -1},
	} {
		atoms, lone, bonds, err := read(strings.Fields(x.drawing))
		if err != nil {
			t.Fatal(err)
		}
		n := 0
		for _, l := range lone {
			n += l
		}
		for _, b := range bonds {
			n += 2 * b.lines
		}
		if n != x.electrons {
			t.Errorf("%s has %d electrons, want %d", x.name, n, x.electrons)
		}
		q, count := charges(atoms, lone, bonds)
		if f := faults(atoms, q, count, x.charge); len(f) > 0 {
			t.Errorf("%s: %v", x.name, f)
		}
		want := make([]int, len(atoms))
		want[0] = x.charge
		if !slices.Equal(q, want) {
			t.Errorf("%s: the charges are %v, want %v", x.name, q, want)
		}
	}
}

// The other drawings of Section 10.2, with the charges that the text works out.
func TestCharges(t *testing.T) {
	for _, x := range []struct {
		drawing string
		charge  int
		want    []int
	}{
		{"O:2 C:0 O:6 1#2 2-3", 0, []int{1, 0, -1}},
		{"N:0 H:0 H:0 H:0 H:0 1-2 1-3 1-4 1-5", 1, []int{1, 0, 0, 0, 0}},
		{"S:4 C:0 N:4 1=2 2=3", -1, []int{0, 0, -1}},
		{"S:6 C:0 N:2 1-2 2#3", -1, []int{-1, 0, 0}},
		{"S:2 C:0 N:6 1#2 2-3", -1, []int{1, 0, -2}},
		{"C:2 O:2 1#2", 0, []int{-1, 1}},
	} {
		atoms, lone, bonds, err := read(strings.Fields(x.drawing))
		if err != nil {
			t.Fatal(err)
		}
		q, count := charges(atoms, lone, bonds)
		if !slices.Equal(q, x.want) || len(faults(atoms, q, count, x.charge)) > 0 {
			t.Errorf("%s: %v, want %v; %v", x.drawing, q, x.want, faults(atoms, q, count, x.charge))
		}
	}
}

func TestRun(t *testing.T) {
	var b strings.Builder
	if err := run(strings.Fields("O:4 C:0 O:6 1=2 2-3"), &b); err != nil {
		t.Fatal(err)
	}
	want := `1 O   charge +0  counts 8
2 C   charge +1  counts 6
3 O   charge -1  counts 8
look again: atom 2, C, counts 6 electrons and not 8
`
	if b.String() != want {
		t.Errorf("got\n%s\nwant\n%s", b.String(), want)
	}
	b.Reset()
	if err := run(strings.Fields("O:6 O:6 1=2"), &b); err != nil { // question 3 of Section 10.1
		t.Fatal(err)
	}
	if strings.Count(b.String(), "look again") != 3 || !strings.Contains(b.String(), "wrong number of electrons: +4") {
		t.Errorf("got\n%s", b.String())
	}
	for _, bad := range []string{"", "O", "O:9", "Q:1", "O:4 1=2", "O:4 C:0 1=1", "O:4 C:0 1=3", "O:4 C:0 1=2 O:4", "-charge x O:4"} {
		if run(strings.Fields(bad), &b) == nil {
			t.Errorf("%q gives no error", bad)
		}
	}
}
