package main

import (
	"math"
	"strings"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: %.6f, want %.6f", name, got, want)
	}
}

// The derivation of Section 12.2: alpha + beta for the sum and alpha - beta for the difference.
func TestLevels(t *testing.T) {
	for _, c := range [][2]float64{{-13.6, -2}, {-13.6, -0.01}, {0, -1}, {-5, 3}, {7, -20}} {
		x, e := level(c[0], c[1], 0.1, 10)
		near(t, "the sum, x", x, 1, 1e-9)
		near(t, "the sum, energy", e, c[0]+c[1], 1e-9)
		x, e = level(c[0], c[1], -10, -0.1)
		near(t, "the difference, x", x, -1, 1e-9)
		near(t, "the difference, energy", e, c[0]-c[1], 1e-9)
	}
	_, e := level(-13.6, 0, 0.1, 10)
	near(t, "no coupling", e, -13.6, 0)
}

// The cloud in the middle, from the worked example: 1.26 times two half clouds at 106 pm, and nothing in the difference.
func TestMiddle(t *testing.T) {
	const d = 106
	one := math.Exp(-d / 2 / bohr)
	near(t, "the middle of the sum", math.Pow(height(0, d, 1)/one, 2), 1.26, 0.005)
	near(t, "the middle of the difference", height(0, d, -1), 0, 1e-15)
}

// The cloud holds one electron. In rings round the line, the wave of the sum and that of the difference.
func TestOneElectron(t *testing.T) {
	const d, step, far = 106.0, 4.0, 800.0
	for _, x := range []float64{1, -1} {
		sum := 0.0
		for z := -far + step/2; z < far; z += step {
			for r := step / 2; r < far; r += step {
				a, b := math.Exp(-math.Hypot(z+d/2, r)/bohr), math.Exp(-math.Hypot(z-d/2, r)/bohr)
				h := (a + x*b) / math.Sqrt(1+x*x+2*x*overlap(d))
				sum += h * h * 2 * math.Pi * r * step * step
			}
		}
		near(t, "one electron", sum/(math.Pi*bohr*bohr*bohr), 1, 0.002)
	}
}

func TestRun(t *testing.T) {
	var b strings.Builder
	if err := run(nil, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.HasPrefix(b.String(), "the mix 1 : +1.000 has -15.600 eV\nthe mix 1 : -1.000 has -11.600 eV\n") || strings.Count(b.String(), "\n") != 29 {
		t.Errorf("got\n%s", b.String())
	}
	for _, bad := range []string{"-alpha x", "-beta NaN", "-distance 0", "1"} {
		if run(strings.Fields(bad), &b) == nil {
			t.Errorf("%q gives no error", bad)
		}
	}
}
