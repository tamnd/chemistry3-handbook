package main

import (
	"math"
	"strings"
	"testing"
)

// hydrogen gives the wavelength of the jump between two levels, in nm, by the law of Rydberg in Section 5.3, to 0.01 nm.
func hydrogen(low, high float64) float64 {
	return math.Round(100/(1.09678e-2*(1/(low*low)-1/(high*high)))) / 100
}

// same tells whether the ladder is want, or want upside down.
func same(got, want []float64, tol float64) bool {
	if len(got) != len(want) {
		return false
	}
	up, down := true, true
	n := len(want) - 1
	for i := range want {
		up = up && math.Abs(got[i]-want[i]) < tol
		down = down && math.Abs(got[i]-(want[n]-want[n-i])) < tol
	}
	return up || down
}

func TestHydrogen(t *testing.T) {
	level := func(n float64) float64 { return 13.598 * (1 - 1/(n*n)) }
	energies := func(nm ...float64) (out []float64) {
		for _, x := range nm {
			out = append(out, hc/x)
		}
		return out
	}
	// The three lines of the table in Section 5.4.
	if got := shortest(energies(121.57, 656.46, 102.57)); !same(got, []float64{0, level(2), level(3)}, 0.005) {
		t.Errorf("three lines: %v", got)
	}
	// All six lines between the levels 1 to 4, in no order.
	six := energies(hydrogen(3, 4), hydrogen(1, 3), hydrogen(2, 4), hydrogen(1, 2), hydrogen(2, 3), hydrogen(1, 4))
	if got := shortest(six); !same(got, []float64{0, level(2), level(3), level(4)}, 0.005) {
		t.Errorf("six lines: %v", got)
	}
	// The four lines that an eye can see need five levels, 2 to 6.
	four := energies(hydrogen(2, 3), hydrogen(2, 4), hydrogen(2, 5), hydrogen(2, 6))
	if got := shortest(four); len(got) != 5 {
		t.Errorf("four lines: %v, want five levels", got)
	}
}

// The invented element of the questions of Section 5.4: levels at -9, -5 and -3 eV.
func TestInvented(t *testing.T) {
	if got := shortest([]float64{2, 4, 6}); !same(got, []float64{0, 4, 6}, 1e-9) {
		t.Errorf("got %v", got)
	}
}

func TestRun(t *testing.T) {
	var b strings.Builder
	if err := run([]string{"121.57", "656.46", "102.57"}, &b); err != nil {
		t.Fatal(err)
	}
	if !strings.HasPrefix(b.String(), "3 lines, 3 levels") || !strings.Contains(b.String(), " 0.00 10.20 12.09") {
		t.Errorf("got %s", b.String())
	}
	for _, bad := range []string{"", "x", "-5", "0", "NaN", "1 2 3 4 5 6 7 8 9"} {
		if run(strings.Fields(bad), &b) == nil {
			t.Errorf("%q gives no error", bad)
		}
	}
}
