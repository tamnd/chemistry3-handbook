package main

import (
	"math"
	"strings"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: %.5f, want %.5f", name, got, want)
	}
}

func TestEnergy(t *testing.T) {
	// The worked example of Section 14.3.
	near(t, "water", energy(1.85, 1, 300, 0), -15.3, 0.05)
	near(t, "hydrogen chloride", energy(1.08, 1, 400, 0), -2.2, 0.05)
	// Turned by a right angle nothing is left, and turned round the sign changes.
	near(t, "90 degrees", energy(1.85, 1, 300, math.Pi/2), 0, 1e-4)
	near(t, "180 degrees", energy(1.85, 1, 300, math.Pi), -energy(1.85, 1, 300, 0), 1e-6)
	// Small dipoles follow the cosine and the third power of the distance.
	for _, a := range []float64{0.3, 1, 2, 3} {
		near(t, "cosine", energy(1.85, 1, 300, a), energy(1.85, 1, 300, 0)*math.Cos(a), 2e-4)
	}
	near(t, "twice the distance", energy(1.85, 1, 300, 0)/energy(1.85, 1, 600, 0), 8, 1e-3)
	// Long ones follow the exact sum of the derivation, step 4.
	const d, r = 100.0, 300.0
	q := 1.85 / debye / d
	near(t, "long dipoles", energy(1.85, d, r, 0), -2*whole*q*q*d*d/(r*(r*r-d*d)), 1e-9)
}

func TestRun(t *testing.T) {
	var b strings.Builder
	if err := run(nil, &b); err != nil {
		t.Fatal(err)
	}
	for _, s := range []string{"angle  kJ/mol\n    0   -15.3\n", "\n   90     0.0\n", "\n  180    15.3\n"} {
		if !strings.Contains(b.String(), s) {
			t.Errorf("no %q in\n%s", s, b.String())
		}
	}
	for _, bad := range []string{"-moment -1", "-distance 50", "-length 0", "-length 290", "-moment NaN", "x"} {
		if run(strings.Fields(bad), &b) == nil {
			t.Errorf("%q gives no error", bad)
		}
	}
}
