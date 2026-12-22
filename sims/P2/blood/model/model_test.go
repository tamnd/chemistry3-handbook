package model

import (
	"math"
	"testing"

	cave "github.com/tamnd/chemistry3-handbook/sims/P2/cave-drip/model"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.10g, want %.10g within %g", what, got, want, tol)
	}
}

var rest = Blood{Bicarb, AtRest}

func both(t *testing.T, b Blood, acid float64) (closed, open State) {
	t.Helper()
	closed, err := b.Closed(acid)
	if err != nil {
		t.Fatal(err)
	}
	open, err = b.Open(acid)
	if err != nil {
		t.Fatal(err)
	}
	return closed, open
}

// The numbers of Section 9.5, each from a sum by hand there.
func TestTheText(t *testing.T) {
	c, o := both(t, rest, 0)
	near(t, "at rest, closed", c.PH, 7.40, 0.005)
	near(t, "at rest, open", o.PH, 7.40, 0.005)
	near(t, "the capacity, closed", c.Capacity, 2.7, 0.05)
	near(t, "the capacity, open", o.Capacity, 55, 0.5)
	near(t, "the factor", o.Capacity/c.Capacity, 20.5, 0.06)
	c, o = both(t, rest, 10)
	near(t, "10 mmol, closed", c.PH, 6.20, 0.005)
	near(t, "10 mmol, open", o.PH, 7.16, 0.005)
	_, sick := both(t, Blood{24, 8.00}, 0)
	near(t, "the sick lung", sick.PH, 7.22, 0.005)
	_, high := both(t, Blood{24, 1.77}, 0)
	near(t, "Everest, the lungs alone", high.PH, 7.87, 0.006)
	_, high = both(t, Blood{8.0, 1.77}, 0)
	near(t, "Everest, with the kidneys", high.PH, 7.40, 0.006)
	c, _ = both(t, Blood{25.2, 1.2 / PerKPa}, 14)
	near(t, "the rowers in a bottle", c.PH, 5.97, 0.005)
}

// As long as there is base, each proton takes one, and the two short formulas of the text hold.
func TestShortFormulas(t *testing.T) {
	s := PerKPa * AtRest
	for acid := 0.0; acid <= 23; acid += 0.5 {
		c, o := both(t, rest, acid)
		tol := 1e-3
		if acid > 18 {
			tol = 0.01 // the bottle is so acid that its H3O+ counts beside the little base that is left
		}
		near(t, "closed", c.PH, PK+math.Log10((Bicarb-acid)/(s+acid)), tol)
		near(t, "open", o.PH, PK+math.Log10((Bicarb-acid)/s), 1e-3)
		near(t, "the gas that left", o.Gone, acid, 0.003)
	}
}

// In each state the charges add up to zero, the pair of partners meets its constant, and the bottle keeps its carbon.
func TestBalances(t *testing.T) {
	for _, b := range []Blood{rest, {4, 1.33}, {40, 10.33}, {40, 1.33}, {4, 10.33}} {
		for _, acid := range []float64{0, 3, 10, 23.9, 24, 24.1, 40, 60, 500} {
			c, o := both(t, b, acid)
			for _, s := range []State{c, o} {
				near(t, "charge", 1000*b.strong(acid)+s.H-s.OH-s.HCO3, 0, 1e-10)
				near(t, "the pair", math.Log10(s.HCO3*s.H/1000/s.CO2), -PK, 1e-12)
				near(t, "water", math.Log10(s.H/1000*s.OH/1000), -PKw, 1e-12)
			}
			near(t, "carbon in the bottle", c.HCO3+c.CO2, b.Base+PerKPa*b.Pressure, 1e-10)
			if acid > 0 && !(c.PH < o.PH) {
				t.Errorf("%v with %g of acid: the bottle has pH %g, and the open blood %g", b, acid, c.PH, o.PH)
			}
		}
	}
}

// The capacity is the slope of the curve of acid against pH.
func TestCapacityIsTheSlope(t *testing.T) {
	const d = 1e-4
	for acid := 1.0; acid < 40; acid += 3 {
		c, o := both(t, rest, acid)
		c1, o1 := both(t, rest, acid-d)
		c2, o2 := both(t, rest, acid+d)
		near(t, "closed", 2*d/(c1.PH-c2.PH)/c.Capacity, 1, 1e-4)
		near(t, "open", 2*d/(o1.PH-o2.PH)/o.Capacity, 1, 1e-4)
	}
}

// When there is more acid than base, no door helps: what is left over is H3O+ in both vessels.
func TestTheBaseIsGone(t *testing.T) {
	c, o := both(t, rest, 34)
	near(t, "closed", c.PH, 2.00, 0.01)
	near(t, "open", o.PH, 2.00, 0.01)
}

// What the model leaves out: water makes OH- with the constant of PHREEQC, and less than 0.2 percent of the carbon is
// carbonate in pure water at 37 °C and pH 7.4.
func TestLeftOut(t *testing.T) {
	k := cave.At(37)
	near(t, "pKw", -k.W, PKw, 0.01)
	if part := math.Pow(10, 7.4+k.C2); !(part < 0.002) {
		t.Errorf("CO3-- is %.4f of HCO3-", part)
	}
}

func TestBadInput(t *testing.T) {
	for _, x := range [][3]float64{{0, 5, 1}, {24, 0, 1}, {24, 5, -1}, {math.NaN(), 5, 1}, {24, math.Inf(1), 1}, {24, 5, 1001}} {
		if _, err := (Blood{x[0], x[1]}).Open(x[2]); err == nil {
			t.Errorf("open %v: no error", x)
		}
		if _, err := (Blood{x[0], x[1]}).Closed(x[2]); err == nil {
			t.Errorf("closed %v: no error", x)
		}
	}
}
