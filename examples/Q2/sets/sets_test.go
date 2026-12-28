package sets

import (
	"math"
	"testing"
)

func TestCount(t *testing.T) {
	// The numbers of functions that PySCF printed for water, folder data/Q2/water-ladder
	for set, want := range map[string]int{"STO-3G": 7, "6-31G": 13, "6-31G*": 18, "cc-pVDZ": 24, "def2-TZVP": 43, "cc-pVTZ": 58, "cc-pVQZ": 115} {
		if got, err := Molecule(set, 2, 1); err != nil || got != want {
			t.Errorf("water in %s: %d functions and %v, want %d", set, got, err, want)
		}
	}
	for _, bad := range []string{"3x", "0s", "ss"} {
		if _, err := Count(bad); err == nil {
			t.Errorf("%q was read without a complaint", bad)
		}
	}
	if _, err := Molecule("6-31", 2, 1); err == nil {
		t.Error("a set that is not in the list was counted")
	}
}

func TestLimit(t *testing.T) {
	for rung := 2.0; rung < 6; rung++ {
		e := func(x float64) float64 { return -0.3 + 0.7/(x*x*x) }
		if got := Limit(rung, e(rung), e(rung+1)); math.Abs(got+0.3) > 1e-12 {
			t.Errorf("rungs %.0f and %.0f: %.6f, want -0.3", rung, rung+1, got)
		}
	}
}
