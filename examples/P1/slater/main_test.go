package main

import (
	"math"
	"strings"
	"testing"
)

func TestCharge(t *testing.T) {
	for _, x := range []struct {
		name    string
		protons int
		shells  []int
		want    float64
	}{
		// The four atoms of the worked example in Section 8.1.
		{"Na", 11, []int{2, 8, 1}, 2.20},
		{"Mg", 12, []int{2, 8, 2}, 2.85},
		{"Cl", 17, []int{2, 8, 7}, 6.10},
		{"K", 19, []int{2, 8, 8, 1}, 2.20},
		// Ten electrons each, Section 8.2.
		{"F-", 9, []int{2, 8}, 4.85},
		{"Ne", 10, []int{2, 8}, 5.85},
		{"Na+", 11, []int{2, 8}, 6.85},
		{"H", 1, []int{1}, 1},
		{"Fe", 26, []int{2, 8, 14, 2}, 3.75},
		{"He", 2, []int{2}, 1.70},
	} {
		if got := charge(x.protons, x.shells); math.Abs(got-x.want) > 1e-9 {
			t.Errorf("%s: %.4f, want %.2f", x.name, got, x.want)
		}
	}
	// From manganese to iron the new electron goes into 3d, one shell deeper.
	if d := charge(26, []int{2, 8, 14, 2}) - charge(25, []int{2, 8, 13, 2}); math.Abs(d-0.15) > 1e-9 {
		t.Errorf("from Mn to Fe the charge grows by %.4f", d)
	}
	// One step along a row leaves 0.65 more.
	for e := 1; e < 8; e++ {
		if d := charge(11+e, []int{2, 8, e + 1}) - charge(10+e, []int{2, 8, e}); math.Abs(d-0.65) > 1e-9 {
			t.Errorf("step %d gives %.4f", e, d)
		}
	}
}

func TestRun(t *testing.T) {
	var b strings.Builder
	if err := run(strings.Fields("17 2 8 7"), &b); err != nil {
		t.Fatal(err)
	}
	if b.String() != "hidden 10.90, left 6.10\n" {
		t.Errorf("got %q", b.String())
	}
	for _, bad := range []string{"", "17", "17 2 9 7", "17 2 x", "0 2", "17 2 8 0", "17 2.5"} {
		if run(strings.Fields(bad), &b) == nil {
			t.Errorf("%q gives no error", bad)
		}
	}
}
