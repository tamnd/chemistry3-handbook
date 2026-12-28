package states

import (
	"math"
	"strings"
	"testing"
)

func near(t *testing.T, what string, got, want, within float64) {
	t.Helper()
	if math.Abs(got-want) > within {
		t.Errorf("%s: %.4f, want %.4f", what, got, want)
	}
}

// The wanted numbers come from figs/Q2/_q2_06_numbers.py, which does not use this package. The entropy of
// nitrogen in the table of CODATA is 191.609.
func TestParts(t *testing.T) {
	near(t, "flight of N2", Flight(28.0061, 298.15, 1e5), 150.416, 0.001)
	near(t, "turn of N2", Turn([]float64{1.989582}, 2, 298.15), 41.179, 0.001)
	near(t, "shake of N2", Shake(2330, 298.15), 0.0013, 0.0001)
	near(t, "flight of water", Flight(18.015, 298.15, 1e5), 144.914, 0.001)
	near(t, "turn of water", Turn([]float64{27.877, 14.512, 9.285}, 2, 298.15), 43.770, 0.001)
	near(t, "turn of an atom", Turn(nil, 1, 298.15), 0, 0)
	for _, c := range []struct{ wave, spring, mix float64 }{
		{10, 33.52, 21.51}, {20, 27.76, 18.64}, {50, 20.16, 15.14}, {100, 14.45, 13.20}, {200, 8.92, 8.93},
	} {
		near(t, "spring", Shake(c.wave, 298.15), c.spring, 0.006)
		near(t, "mix", Mixed(c.wave, 298.15), c.mix, 0.006)
	}
	near(t, "zero of 3000", Zero(3000), 17.94, 0.01)
	near(t, "warm of 100", Warm(100, 298.15), 1.93, 0.01)
}

// G = H - TS, so the slope of G with the temperature is -S. The two come from different functions.
func TestSlopeOfGibbs(t *testing.T) {
	g := Gas{Energy: -1, Mass: 18.015, Same: 2, Constants: []float64{27.877, 14.512, 9.285}, Waves: []float64{3657, 1595, 3756, 90}}
	const d = 0.01
	up, down := g.Staircase(298.15+d, 1e5, Shake), g.Staircase(298.15-d, 1e5, Shake)
	near(t, "slope", -1000*(up.Gibbs()-down.Gibbs())/(2*d), g.Staircase(298.15, 1e5, Shake).Entropy(), 0.001)
}

func TestImaginary(t *testing.T) {
	g := Gas{Mass: 17.031, Same: 6, Constants: []float64{10, 10, 5}, Waves: []float64{-800, 1500}}
	s := g.Staircase(298.15, 1e5, Shake)
	if s.LeftOut != 1 {
		t.Errorf("left out %d waves, want 1", s.LeftOut)
	}
	near(t, "zero", s.Zero, Zero(1500), 1e-9)
}

func TestRead(t *testing.T) {
	g, err := Read(strings.NewReader("# a remark\nname carbon dioxide\nenergy -188.5\nmass 44.009\nsame 2\nturn 0.39\nwaves 667 667\nwaves 1333 2349\n"))
	if err != nil {
		t.Fatal(err)
	}
	if g.Name != "carbon dioxide" || len(g.Waves) != 4 || g.Same != 2 || g.Mass != 44.009 {
		t.Errorf("got %+v", g)
	}
	for text, want := range map[string]string{
		"mass heavy":            `line 1: "heavy" is not a number`,
		"mass 18\nmass 1 2":     "line 2: mass has 2 numbers, and it needs one",
		"mass 18\nwave 100":     `line 2: the word "wave" is not known`,
		"waves 100":             "no mass was given",
		"mass 18\nsame 0":       "the number of equal turns is 0, and it is at least 1",
		"mass 18\nturn 1.0 2.0": "there are 2 constants of turning, and it is 0, 1 or 3",
	} {
		if _, err := Read(strings.NewReader(text)); err == nil || err.Error() != want {
			t.Errorf("%q: %v, want %q", text, err, want)
		}
	}
}
