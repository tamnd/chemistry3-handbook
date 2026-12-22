package model

import (
	"math"
	"math/rand/v2"
	"testing"

	ph "github.com/tamnd/chemistry3-handbook/sims/P2/ph-solver/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/eq"
)

const kw = 1e-14

func base(c float64) ph.Mix { return ph.Mix{Strong: c, PKw: ph.PKw} }

func acid(c float64, charge int, pk ...float64) ph.Mix {
	return ph.Mix{Families: []ph.Family{{Conc: c, Charge: charge, PK: pk}}, PKw: ph.PKw}
}

func solve(t *testing.T, x Titration, v float64) ph.Answer {
	t.Helper()
	a, err := x.Solve(v)
	if err != nil {
		t.Fatal(err)
	}
	return a
}

func near(t *testing.T, what string, got, want, by float64) {
	t.Helper()
	if !(math.Abs(got-want) <= by) {
		t.Errorf("%s: %.8g, want %.8g within %.2g", what, got, want, by)
	}
}

// Half way to the equivalence point the pH of a 0.10 mol/L acid is its pKa.
func TestHalfWay(t *testing.T) {
	for _, pk := range []float64{4, 4.76, 6, 7, 8, 9.25} {
		x := Titration{acid(0.10, 0, pk), base(0.10), 20}
		v, ok := x.Equivalence(0.5)
		if !ok || math.Abs(v-10) > 1e-12 {
			t.Fatalf("half way at %g", v)
		}
		near(t, "pH at half way", solve(t, x, v).PH, pk, 0.01)
	}
}

// 100 mL of a buffer with 0.10 mol/L of each partner, and 100 mL of water, each with 1.0 mL of a strong acid, 1.0 mol/L.
// By hand: 9 mmol of the base and 11 mmol of the acid are left, so the pH falls by log10(11/9) = 0.087.
func TestBuffer(t *testing.T) {
	f := acid(0.20, 0, 4.76)
	f.Strong = 0.10
	near(t, "the buffer", solve(t, Titration{f, base(-1), 100}, 0).PH, 4.76, 0.005)
	near(t, "the buffer with acid", solve(t, Titration{f, base(-1), 100}, 1).PH, 4.76-math.Log10(11.0/9), 0.001)
	near(t, "water with acid", solve(t, Titration{base(0), base(-1), 100}, 1).PH, 2.00, 0.005)
	near(t, "the best capacity", Capacity(acid(0.20, 0, 4.76), 4.76), 0.115, 0.0005)
}

func random(r *rand.Rand) Titration {
	x := Titration{Flask: base(0.1 * (r.Float64() - 0.5)), Burette: base(0.02 + r.Float64()/5), Volume: 5 + 50*r.Float64()}
	for range 1 + r.IntN(4) {
		f := ph.Family{Conc: math.Pow(10, -5*r.Float64()) / 5, Charge: r.IntN(3) - 1}
		p := 1 + 5*r.Float64()
		for range 1 + r.IntN(3) {
			f.PK = append(f.PK, p)
			p += 0.5 + 4*r.Float64()
		}
		x.Flask.Families = append(x.Flask.Families, f)
	}
	return x
}

// Random mixtures: the capacity from the formula and from the slope of the curve agree to 1 part in 10^4, the ion product
// holds, and the pH that the halving finds after a volume is the pH for which the direct formula gives this volume.
func TestCurve(t *testing.T) {
	r := rand.New(rand.NewPCG(1922, 1))
	for range 300 {
		x := random(r)
		for range 10 {
			v := 60 * r.Float64()
			a := solve(t, x, v)
			near(t, "ion product", a.H*a.OH/kw, 1, 1e-12)
			back, ok := x.At(a.PH)
			if !ok {
				t.Fatalf("no volume for pH %g", a.PH)
			}
			near(t, "volume", back, v, 1e-9*(v+x.Volume))
			m, err := x.Mixed(v)
			if err != nil {
				t.Fatal(err)
			}
			near(t, "slope over formula", x.Slope(a.PH)/Capacity(m, a.PH), 1, 1e-4)
			// the same with points of the curve itself, away from the jump
			if c := Capacity(m, a.PH); c > 0.003 {
				d := 1e-4 * c * (v + x.Volume)
				up, down := solve(t, x, v+d).PH, solve(t, x, math.Max(0, v-d)).PH
				rise := (up - down) / (v + d - math.Max(0, v-d))
				near(t, "slope of the curve over formula", charge(x.Burette, a.PH)/(rise*(v+x.Volume))/c, 1, 1e-3)
			}
		}
	}
}

// The formula of the chapter for one weak acid.
func TestCapacity(t *testing.T) {
	const c, ka = 0.05, 1e-5
	for x := 1.0; x < 13; x += 0.25 {
		h := math.Pow(10, -x)
		near(t, "capacity", Capacity(acid(c, 0, 5), x)/(math.Ln10*(c*ka*h/((ka+h)*(ka+h))+h+kw/h)), 1, 1e-12)
	}
}

// Another road to the same mixture: chem/eq moves the reactions with hydroxide and with water until Qr = K. It knows
// nothing of a balance of charges.
func TestEq(t *testing.T) {
	x := Titration{acid(0.10, 0, 6.37, 10.33), base(0.10), 0.020}
	for _, v := range []float64{0, 0.001, 0.010, 0.0199, 0.020, 0.025, 0.030, 0.040, 0.060} {
		m := eq.Mix{ // CO2, HCO3-, CO3--, OH-, H3O+, water
			N:     []float64{0.0020, 0, 0, 0.10 * v, 0, 55.5 * (v + 0.020)},
			Phase: []eq.Phase{eq.Solute, eq.Solute, eq.Solute, eq.Solute, eq.Solute, eq.Pure},
			V:     v + 0.020,
		}
		pk := func(p float64) float64 { return -math.Ln10 * p }
		got, err := m.Solve(
			eq.Reaction{Nu: []float64{-1, 1, 0, -1, 0, 1}, LnK: pk(6.37 - 14)},
			eq.Reaction{Nu: []float64{0, -1, 1, -1, 0, 1}, LnK: pk(10.33 - 14)},
			eq.Reaction{Nu: []float64{0, 0, 0, 1, 1, -2}, LnK: pk(14)},
		)
		if err != nil {
			t.Fatal(v, err)
		}
		near(t, "pH against chem/eq", -math.Log10(got.N[4]/m.V), solve(t, x, v).PH, 1e-6)
	}
}

func TestEquivalence(t *testing.T) {
	x := Titration{acid(0.050, 0, 2.15, 7.21, 12.34), base(0.10), 20}
	for k := 1.0; k <= 3; k++ {
		v, ok := x.Equivalence(k)
		if !ok || math.Abs(v-10*k) > 1e-12 {
			t.Errorf("k = %g at %g", k, v)
		}
	}
	// ammonia with a strong acid: the ammonium ion takes no proton from the start, so k goes from 1 back to 0
	x = Titration{acid(0.10, 1, 9.25), base(-0.10), 20}
	if v, ok := x.Equivalence(0); !ok || math.Abs(v-20) > 1e-12 {
		t.Errorf("ammonia at %g", v)
	}
	x.Flask.Families = append(x.Flask.Families, x.Flask.Families[0])
	if _, ok := x.Equivalence(1); ok {
		t.Error("two acids have no single equivalence point")
	}
}

func TestBad(t *testing.T) {
	x := Titration{acid(0.1, 0, 5), base(0.1), 20}
	for _, v := range []float64{-1, math.NaN(), math.Inf(1)} {
		if _, err := x.Solve(v); err == nil {
			t.Errorf("volume %g: no error", v)
		}
	}
	x.Volume = 0
	if _, err := x.Solve(1); err == nil {
		t.Error("no volume: no error")
	}
	if _, ok := (Titration{acid(0.1, 0, 5), base(0.1), 20}).At(13.5); ok {
		t.Error("0.1 mol/L of base cannot bring a flask to pH 13.5")
	}
}
