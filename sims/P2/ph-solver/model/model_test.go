package model

import (
	"math"
	"math/rand/v2"
	"testing"
)

func one(conc float64, charge int, pk ...float64) Mix {
	return Mix{Families: []Family{{conc, charge, pk}}, PKw: PKw}
}

func solve(t *testing.T, m Mix) Answer {
	t.Helper()
	a, err := m.Solve()
	if err != nil {
		t.Fatal(err)
	}
	return a
}

func near(t *testing.T, what string, got, want, by float64) {
	t.Helper()
	if !(math.Abs(got-want) <= by) {
		t.Errorf("%s: %.6g, want %.6g within %.2g", what, got, want, by)
	}
}

// The numbers that Chapter 8 prints, each found there by hand.
func TestKnown(t *testing.T) {
	for _, c := range []struct {
		what string
		mix  Mix
		ph   float64
	}{
		{"pure water", Mix{PKw: PKw}, 7.00},
		{"0.10 mol/L ethanoic acid", one(0.10, 0, 4.76), 2.88},
		{"vinegar", one(0.83, 0, 4.76), 2.42},
		{"0.0010 mol/L ethanoic acid", one(0.0010, 0, 4.76), 3.91},
		{"0.10 mol/L ammonia", one(0.10, 1, 9.25), 11.12},
		{"1e-8 mol/L of a strong acid", Mix{Strong: -1e-8, PKw: PKw}, 6.98},
		{"0.020 mol/L of a strong acid", Mix{Strong: -0.020, PKw: PKw}, 1.70},
		{"0.020 mol/L of sodium hydroxide", Mix{Strong: 0.020, PKw: PKw}, 12.30},
	} {
		near(t, c.what, solve(t, c.mix).PH, c.ph, 0.005)
	}
}

// One weak acid: h is the positive root of h^3 + Ka h^2 - (Kw + Ka c) h - Ka Kw = 0, from Newton steps that start above
// the root, where the cubic is convex.
func TestCubic(t *testing.T) {
	kw := math.Pow(10, -PKw)
	for _, pk := range []float64{0, 2, 4.76, 9.25, 12} {
		for c := 1e-9; c < 5; c *= 7 {
			ka := math.Pow(10, -pk)
			h := math.Sqrt(ka*c+kw) * 1.01
			for range 200 {
				h -= (((h+ka)*h-(kw+ka*c))*h - ka*kw) / ((3*h+2*ka)*h - (kw + ka*c))
			}
			got := solve(t, one(c, 0, pk)).H
			near(t, "h against the cubic", got/h, 1, 1e-9)
			if got >= math.Sqrt(ka*c+kw) {
				t.Errorf("pKa %g, c %g: h is not below sqrt(Ka c + Kw)", pk, c)
			}
		}
	}
}

func random(r *rand.Rand) Mix {
	m := Mix{PKw: PKw, Strong: 0.2 * (r.Float64() - 0.5), Inert: 0.05 * r.Float64()}
	for range 1 + r.IntN(4) {
		f := Family{Conc: math.Pow(10, -7*r.Float64()) / 5, Charge: r.IntN(3) - 1}
		p := 1 + 4*r.Float64()
		for range 1 + r.IntN(3) {
			f.PK = append(f.PK, p)
			p += 1 + 4*r.Float64()
		}
		m.Families = append(m.Families, f)
	}
	return m
}

// Random mixes: the charges close to 1e-15 mol/L, the forms of a family add up, and each pair of forms meets its Ka.
func TestBalance(t *testing.T) {
	r := rand.New(rand.NewPCG(1923, 1))
	for n := range 400 {
		m := random(r)
		m.Activity = n%2 == 1
		a := solve(t, m)
		near(t, "charge", a.Charge, 0, 1e-15)
		i := 0.0
		if m.Activity {
			i = a.Ionic
		}
		for k, f := range m.Families {
			sum := 0.0
			for _, x := range a.Forms[k] {
				sum += x
			}
			near(t, "mass", sum/f.Conc, 1, 1e-12)
			for j, p := range f.PK {
				x, y := a.Forms[k][j], a.Forms[k][j+1]
				if x < 1e-280 || y < 1e-280 {
					continue
				}
				got := a.PH - math.Log10(y/x) - LogGamma(f.Charge-j-1, i) + LogGamma(f.Charge-j, i)
				near(t, "pKa", got, p, 1e-9)
			}
		}
	}
}

// The end points are half way between two pKa, and a half and half mix sits at its pKa, when the water does not matter.
func TestHalfWay(t *testing.T) {
	near(t, "sodium hydrogencarbonate", solve(t, Mix{Families: []Family{{0.10, 0, []float64{6.37, 10.33}}}, Strong: 0.10, PKw: PKw}).PH, (6.37+10.33)/2, 0.01)
	near(t, "equal acid and base", solve(t, Mix{Families: []Family{{0.20, 0, []float64{4.76}}}, Strong: 0.10, PKw: PKw}).PH, 4.76, 0.001)
}

// Activities: 0.025 mol of KH2PO4 and of Na2HPO4 in a litre measure 6.860 at 25 °C (Bates and Acree 1945, Table 8).
// The pKa of H2PO4- is 7.198 there. Without activities the answer is 7.20, far off. The simple law comes to a few
// hundredths.
func TestPhosphate(t *testing.T) {
	m := Mix{Families: []Family{{0.050, 0, []float64{2.15, 7.198, 12.34}}}, Strong: 0.075, PKw: PKw}
	near(t, "no activities", solve(t, m).PH, 7.198, 0.002)
	m.Activity = true
	a := solve(t, m)
	near(t, "ionic strength", a.Ionic, 0.10, 0.001)
	near(t, "with activities", a.PH, 6.860, 0.05)
}

func TestSlope(t *testing.T) { near(t, "A", Slope(), 0.51, 0.003) }

func TestBad(t *testing.T) {
	for _, m := range []Mix{one(-1, 0, 4), one(1, 0), one(1, 0, math.NaN()), {Strong: math.Inf(1), PKw: 14}, {Inert: -1, PKw: 14}} {
		if _, err := m.Solve(); err == nil {
			t.Errorf("%v: no error", m)
		}
	}
}
