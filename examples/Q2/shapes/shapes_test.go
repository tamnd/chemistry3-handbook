package shapes

import (
	"math"
	"testing"
)

var butane = []Shape{{0, 1}, {2.76, 2}}

func near(t *testing.T, what string, got, want, by float64) {
	t.Helper()
	if math.Abs(got-want) > by {
		t.Errorf("%s: %.5f, want %.5f", what, got, want)
	}
}

func TestShares(t *testing.T) {
	// The numbers of the chapter, from a separate calculation in Python
	for kelvin, want := range map[float64]float64{100: 0.933, 298.15: 0.604, 1000: 0.411, 10000: 0.341} {
		near(t, "anti butane", Shares(butane, kelvin)[0], want, 0.0005)
	}
	crowd := Shares([]Shape{{0, 1}, {5, 20}}, 298.15)
	near(t, "twenty shapes at 5 kJ/mol", crowd[1], 0.73, 0.005)
	near(t, "sum", crowd[0]+crowd[1], 1, 1e-12)
}

func TestSharesDoNotSeeTheZero(t *testing.T) {
	a, b := Shares(butane, 298.15), Shares([]Shape{{-7000, 1}, {-7000 + 2.76, 2}}, 298.15)
	near(t, "another zero", a[0], b[0], 1e-9)
}

func TestEntropy(t *testing.T) {
	near(t, "butane", Entropy(butane, 298.15), 7.87, 0.005)
	near(t, "hot butane", Entropy(butane, 1e9), 1000*R*math.Log(3), 1e-6)
	// The two ways to the Gibbs energy of the mixture
	w := Shares(butane, 298.15)
	long := w[1]*2.76 - 298.15*Entropy(butane, 298.15)/1000
	short := -R * 298.15 * math.Log(1+2*math.Exp(-2.76/(R*298.15)))
	near(t, "mixture", long, short, 1e-12)
}

func TestMissed(t *testing.T) {
	near(t, "one in twenty, sixty tries", Missed(0.05, 60), 0.046, 0.0005)
	if n := Tries(0.05, 0.01); n != 90 {
		t.Errorf("%d tries, want 90", n)
	}
	if Missed(0.05, 89) < 0.01 || Missed(0.05, 90) > 0.01 {
		t.Error("the number of tries is not the smallest one")
	}
}
