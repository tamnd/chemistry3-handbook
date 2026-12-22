package model

import (
	"bufio"
	"math"
	"os"
	"strconv"
	"strings"
	"testing"

	onebyone "github.com/tamnd/chemistry3-handbook/sims/P2/one-by-one/model"
)

func base(l Law) Clock { return New(l, 4.5, 1.5, 6.4, 176, 22) }

func at(t *testing.T, c Clock) float64 {
	t.Helper()
	x, err := c.Switch()
	if err != nil {
		t.Fatal(err)
	}
	return x
}

// The faster the fast steps, the closer the switch comes to the formula; from 10^4 up the law of 2019 is within 1 percent of it,
// and from 10^5 up the law of 2025.
func TestFormula(t *testing.T) {
	for _, l := range []Law{Law2019, Law2025} {
		last := math.Inf(1)
		for _, fast := range []float64{1e3, 1e4, 1e5, 1e6} {
			c := base(l)
			c.Fast = fast
			e := math.Abs(at(t, c)/c.Formula() - 1)
			t.Logf("law %d, fast %g: %.3f %% from the formula", l, fast, 100*e)
			if e >= last {
				t.Errorf("law %d, fast %g: the distance to the formula does not fall", l, fast)
			}
			if fast >= base(l).Fast && e > 0.01 {
				t.Errorf("law %d, fast %g: %.2f %% from the formula, want at most 1", l, fast, 100*e)
			}
			last = e
		}
	}
}

// Iodine atoms and vitamin C keep their number, and each vitamin C uses up one peroxide in the end.
func TestConserved(t *testing.T) {
	for _, l := range []Law{Law2019, Law2025} {
		c := base(l)
		y, err := c.Curve([]float64{0, 1, 50, 100, 200, 400, 1000})
		if err != nil {
			t.Fatal(err)
		}
		for i, v := range y {
			m := v[Iodide] + 2*v[Iodine]
			if l == Law2025 {
				m += v[Acid]
			}
			if math.Abs(m-c.M0) > 1e-10 {
				t.Errorf("law %d, row %d: %.13g iodine atoms, want %g", l, i, m, c.M0)
			}
			if s := v[VitaminC] + v[Used]; math.Abs(s-c.C0) > 1e-10 {
				t.Errorf("law %d, row %d: %.13g vitamin C, want %g", l, i, s, c.C0)
			}
		}
	}
}

// With all the iodine as iodide at the start, the law of 2019 is the smooth clock of one-by-one.
func TestSameAsOneByOne(t *testing.T) {
	c := New(Law2019, onebyone.C0, 0, onebyone.M0, 0, TRef)
	want, err := onebyone.Clock{C0: onebyone.C0, M0: onebyone.M0, K0: onebyone.K0, K1: onebyone.K1}.Switch()
	if err != nil {
		t.Fatal(err)
	}
	if got := at(t, c); math.Abs(got/want-1) > 1e-9 {
		t.Errorf("the switch at %.9g s, one-by-one gives %.9g s", got, want)
	}
}

// One constant for the nine mixtures of the paper of 2019, each measured twice, gives its 0.57 L/(mol s). The times are
// fitted by least squares, with no iodine molecules at the start, as the fit of the paper found.
func TestPaper2019(t *testing.T) {
	f, err := os.Open("../../../../data/P2/kerr-2019/extract/switch-times.csv")
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	var num, den float64
	seen := map[string]bool{}
	s := bufio.NewScanner(f)
	for s.Scan() {
		r := strings.Split(s.Text(), ",")
		if len(r) != 10 || r[0] == "part" || strings.HasPrefix(r[0], "#") {
			continue
		}
		if key := strings.Join(r[1:], ","); seen[key] {
			continue
		} else {
			seen[key] = true
		}
		var v [10]float64
		for i := range v {
			if v[i], err = strconv.ParseFloat(r[i], 64); err != nil {
				t.Fatal(err)
			}
		}
		// The time is x/ks, and the model gives x from its own switch.
		c := New(Law2019, 1000*v[4], 0, 1000*v[5], 0, TRef)
		x := at(t, c) * 1000 * KS
		for _, m := range v[6:8] {
			num += x * x
			den += x * m
		}
	}
	if len(seen) != 9 {
		t.Fatalf("%d mixtures, want 9", len(seen))
	}
	k := num / den
	t.Logf("ks = %.4f L/(mol s)", k)
	if math.Abs(k-0.57) > 0.01 {
		t.Errorf("ks = %.4f L/(mol s), the paper has 0.57", k)
	}
}

// Half the peroxide: the law of 2019 does not see it, the law of 2025 waits twice as long. Twice the iodine atoms: a
// quarter of the time in the first law and half of it in the second.
func TestOrders(t *testing.T) {
	for _, l := range []Law{Law2019, Law2025} {
		c := base(l)
		c.B0 = 0
		t0 := at(t, c)
		half, twice := c, c
		half.P0 /= 2
		twice.M0 *= 2
		wantP, wantM := 1.0, 0.25
		if l == Law2025 {
			wantP, wantM = 2, 0.5
		}
		if got := at(t, half) / t0; math.Abs(got/wantP-1) > 0.02 {
			t.Errorf("law %d: half the peroxide gives %.3f times the wait, want %g", l, got, wantP)
		}
		if got := at(t, twice) / t0; math.Abs(got/wantM-1) > 0.02 {
			t.Errorf("law %d: twice the iodine gives %.3f times the wait, want %g", l, got, wantM)
		}
	}
}

// With much more peroxide than vitamin C, eq. (32) of the paper of 2025 becomes its eq. (76).
func TestMuchPeroxide(t *testing.T) {
	c := base(Law2025)
	c.P0 = 1e5
	want := (c.C0 - c.B0) / (c.Rate() * c.M0 * c.P0)
	if got := c.Formula(); math.Abs(got/want-1) > 1e-4 {
		t.Errorf("%g s, want %g s", got, want)
	}
}

// Two temperatures give back Ea.
func TestTemperature(t *testing.T) {
	for _, l := range []Law{Law2019, Law2025} {
		cold, warm := base(l), base(l)
		cold.T, warm.T = 10, 35
		ea := R * math.Log(at(t, cold)/at(t, warm)) / (1/(cold.T+Zero) - 1/(warm.T+Zero))
		if math.Abs(ea/Ea-1) > 1e-6 {
			t.Errorf("law %d: Ea = %.6g J/mol, want %g", l, ea, Ea)
		}
	}
	if k := New(Law2019, 1, 0, 1, 0, TRef).Rate(); k != KS {
		t.Errorf("ks at %g °C is %g, want %g", TRef, k, KS)
	}
}

func TestErrors(t *testing.T) {
	for i, c := range []Clock{
		New(Law2019, 1, 1, 6, 0, 22),   // no vitamin C is left after the first moment
		New(Law2019, 4, 2, 3, 0, 22),   // more atoms in molecules than atoms
		New(Law2025, 4, 0, 6, 3, 22),   // the peroxide runs out first
		New(Law2019, 4, 0, 6, 0, -300), // below 0 K
		New(Law2019, math.NaN(), 0, 6, 0, 22),
		New(Law(7), 4, 0, 6, 100, 22),
	} {
		if _, err := c.Switch(); err == nil {
			t.Errorf("case %d: no error", i)
		}
		if _, err := c.Curve([]float64{0, 1}); err == nil {
			t.Errorf("case %d: no error from Curve", i)
		}
	}
}
