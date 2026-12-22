package eq

import (
	"math"
	"math/rand/v2"
	"testing"
)

func end(t *testing.T, m Mix, rs ...Reaction) Mix {
	t.Helper()
	out, err := m.Solve(rs...)
	if err != nil {
		t.Fatal(err)
	}
	return out
}

func near(t *testing.T, what string, got, want, tolerance float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tolerance) {
		t.Errorf("%s: %.12g, want %.12g", what, got, want)
	}
}

// N2O4 = 2 NO2 at a fixed pressure: the part that splits is sqrt(K/(K + 4p)), from the split and from the joined side.
func TestSplit(t *testing.T) {
	for _, k := range []float64{1e-40, 1e-9, 0.148, 30, 1e8} {
		for _, p := range []float64{0.01, 0.1, 1, 5, 200} {
			r := Reaction{[]float64{-1, 2}, math.Log(k)}
			want := math.Sqrt(k / (k + 4*p))
			for _, start := range [][]float64{{1, 0}, {0, 2}, {0.3, 1.4}} {
				m := end(t, Mix{N: start, Phase: []Phase{Gas, Gas}, P: p}, r)
				near(t, "alpha, relative", m.N[1]/2/want, 1, 1e-9)
				near(t, "rest", m.N[0], 1-want, 1e-9)
			}
		}
	}
}

// H2 + I2 = 2 HI from 1 mol of each: x = 2 sqrt K/(2 + sqrt K) mol of HI for each mol. The volume and the pressure do not matter.
func TestSameNumberOfMoles(t *testing.T) {
	r := Reaction{[]float64{-1, -1, 2}, math.Log(618)}
	want := 2 * math.Sqrt(618) / (2 + math.Sqrt(618))
	near(t, "the number of the plan", want, 1.85, 0.005)
	gases := []Phase{Gas, Gas, Gas}
	for _, m := range []Mix{{P: 1}, {P: 50}, {V: 3, T: 500}} {
		m.Phase = gases
		for _, start := range [][]float64{{1, 1, 0}, {0, 0, 2}} {
			m.N = start
			near(t, "HI", end(t, m, r).N[2], want, 1e-9)
		}
	}
}

// Random reactions with one or two reactions: Qr = K at the end, the coefficients fix the way there, and no small push in
// any direction makes the Gibbs energy lower. Each substance has a mass and each reaction keeps the mass, because a pair
// such as A = B + C and B = A + C would make C from nothing and have no end.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(1864, 1))
	for try := range 3000 {
		n := 4 + r.IntN(2)
		mass := make([]float64, n)
		for i := range mass {
			mass[i] = 1 + r.Float64()
		}
		m := Mix{N: make([]float64, n), Phase: make([]Phase, n), P: math.Exp(4 * (r.Float64() - 0.5))}
		if try%3 == 1 {
			m.P, m.V, m.T = 0, 1+10*r.Float64(), 200+500*r.Float64()
		}
		for i := range m.N {
			m.N[i] = 0.1 + r.Float64()
			if try%3 == 2 {
				m.Phase[i], m.V = Solute, 1
			}
		}
		var rs []Reaction
		for k := range 1 + try%2 {
			nu := make([]float64, n)
			nu[k+1], nu[k+2] = float64(2+r.IntN(2)), float64(r.IntN(3)-1)
			nu[k] = -(float64(nu[k+1]*mass[k+1]) + float64(nu[k+2]*mass[k+2])) / mass[k]
			rs = append(rs, Reaction{nu, 20 * (r.Float64() - 0.5)})
		}
		stop, err := m.Solve(rs...)
		if err != nil {
			_, worst := stop.off(rs)
			t.Fatalf("try %d: %v; %v from %v stops at %v, off by %g", try, err, rs, m.N, stop.N, worst)
		}
		for _, x := range rs {
			near(t, "ln Q", stop.LnQ(x), x.LnK, 1e-7)
			g := stop.Gibbs(make([]float64, len(rs)), rs)
			lo, hi := stop.Limits(x)
			for _, push := range []float64{0.01 * lo, 0.01 * min(hi, 100), 0.5 * lo, 0.5 * min(hi, 100)} {
				e := make([]float64, len(rs))
				for i := range rs {
					if &rs[i].Nu[0] == &x.Nu[0] {
						e[i] = push
					}
				}
				if h := stop.Go(x, push).Gibbs(e, rs); h < g-1e-12 {
					t.Errorf("try %d: a push by %g goes down from %g to %g", try, push, g, h)
				}
			}
		}
	}
}

// Two reactions that share a substance: A = B and A = C end with shares 1 : K1 : K2.
func TestTwoReactions(t *testing.T) {
	m := end(t, Mix{N: []float64{1, 0, 0}, Phase: []Phase{Solute, Solute, Solute}, V: 0.5},
		Reaction{[]float64{-1, 1, 0}, math.Log(3)}, Reaction{[]float64{-1, 0, 1}, math.Log(0.5)})
	near(t, "A", m.N[0], 1/4.5, 1e-9)
	near(t, "B", m.N[1], 3/4.5, 1e-9)
	near(t, "C", m.N[2], 0.5/4.5, 1e-9)
	// The second reaction can begin only when the first has made its substance.
	m = end(t, Mix{N: []float64{1, 0, 0}, Phase: []Phase{Solute, Solute, Solute}, V: 1},
		Reaction{[]float64{0, -1, 1}, math.Log(4)}, Reaction{[]float64{-1, 1, 0}, math.Log(2)})
	near(t, "the last of a chain", m.N[2], 8/11.0, 1e-9)
}

// A solid gives off a gas until the pressure is K, or until the solid is gone.
func TestSolid(t *testing.T) {
	r := Reaction{[]float64{-1, 1, 1}, math.Log(0.2)}
	phases := []Phase{Pure, Pure, Gas}
	full := 0.2 * 10 / (R * 1000)
	m := end(t, Mix{N: []float64{1, 0, 0}, Phase: phases, V: 10, T: 1000}, r)
	near(t, "gas", m.N[2], full, 1e-12)
	m = end(t, Mix{N: []float64{0.01, 0, 0}, Phase: phases, V: 10, T: 1000}, r)
	near(t, "gas from a little solid", m.N[2], 0.01, 0)
	near(t, "solid", m.N[0], 0, 0)
	m = end(t, Mix{N: []float64{0, 0.005, 1}, Phase: phases, V: 10, T: 1000}, r)
	near(t, "the way back stops when the other solid is gone", m.N[1], 0, 0)
}

// A gas that takes no part: at a fixed pressure it thins the others and more N2O4 splits. At a fixed volume it does nothing.
func TestInert(t *testing.T) {
	r := Reaction{[]float64{-1, 2, 0}, math.Log(0.148)}
	phases := []Phase{Gas, Gas, Gas}
	without := end(t, Mix{N: []float64{1, 0, 0}, Phase: phases, P: 1}, r)
	with := end(t, Mix{N: []float64{1, 0, 3}, Phase: phases, P: 1}, r)
	if with.N[1] <= without.N[1] {
		t.Error("at a fixed pressure the inert gas does not help the split")
	}
	a := end(t, Mix{N: []float64{1, 0, 0}, Phase: phases, V: 20, T: 298}, r)
	b := end(t, Mix{N: []float64{1, 0, 3}, Phase: phases, V: 20, T: 298}, r)
	near(t, "fixed volume", b.N[1], a.N[1], 1e-12)
}

// The pair that makes something from nothing gets an error, not a number.
func TestNoEnd(t *testing.T) {
	m := Mix{N: []float64{1, 1, 1}, Phase: []Phase{Gas, Gas, Gas}, P: 1}
	if _, err := m.Solve(Reaction{[]float64{-1, 1, 1}, 5}, Reaction{[]float64{1, -1, 1}, 5}); err == nil {
		t.Error("no error")
	}
}

func TestBad(t *testing.T) {
	r := Reaction{[]float64{-1, 1}, 0}
	gases := []Phase{Gas, Gas}
	for _, m := range []Mix{{}, {N: []float64{-1, 1}, Phase: gases, P: 1}, {N: []float64{1, 1}, Phase: gases}, {N: []float64{1, 1}, Phase: gases, P: -1},
		{N: []float64{1, 1}, Phase: gases, V: 1}, {N: []float64{1, 1}, Phase: []Phase{Gas}, P: 1}, {N: []float64{1, 1}, Phase: []Phase{Solute, Solute}}} {
		if _, err := m.Solve(r); err == nil {
			t.Errorf("%v: no error", m)
		}
	}
	m := Mix{N: []float64{1, 1}, Phase: gases, P: 1}
	for _, x := range []Reaction{{}, {[]float64{0, 0}, 0}, {[]float64{0, 1}, 0}, {[]float64{-1, 1}, math.NaN()}, {[]float64{-1, math.Inf(1)}, 0}} {
		if _, err := m.Solve(x); err == nil {
			t.Errorf("%v: no error", x)
		}
	}
}
