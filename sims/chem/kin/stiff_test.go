package kin

import (
	"math"
	"testing"
)

// build makes a network of the steps with the constants k.
func build(t *testing.T, steps []string, k ...float64) *Network {
	t.Helper()
	w := &Network{}
	for i, s := range steps {
		if err := w.Add(s, k[i]); err != nil {
			t.Fatal(err)
		}
	}
	return w
}

func grid(t0, t1 float64, n int) []float64 {
	out := make([]float64, n+1)
	for i := range out {
		out[i] = t0 + (t1-t0)*float64(i)/float64(n)
	}
	return out
}

// Reactions with an exact solution. Each want gives the concentrations in the order of the species.
func TestExactSolutions(t *testing.T) {
	exp := math.Exp
	const k, l = 0.3, 0.05
	for _, c := range []struct {
		name  string
		steps []string
		k     []float64
		y0    []float64
		want  func(t float64) []float64
	}{
		{"first order", []string{"A -> B"}, []float64{k}, []float64{2, 0},
			func(t float64) []float64 { return []float64{2 * exp(-k*t), 2 - 2*exp(-k*t)} }},
		{"both ways", []string{"A -> B", "B -> A"}, []float64{k, l}, []float64{1, 0},
			func(t float64) []float64 {
				b := k / (k + l) * (1 - exp(-(k+l)*t))
				return []float64{1 - b, b}
			}},
		{"one after the other", []string{"A -> B", "B -> C"}, []float64{k, l}, []float64{1, 0, 0},
			func(t float64) []float64 {
				a, b := exp(-k*t), k/(l-k)*(exp(-k*t)-exp(-l*t))
				return []float64{a, b, 1 - a - b}
			}},
		{"a pair of the same kind", []string{"2 A -> B"}, []float64{k}, []float64{3, 0},
			func(t float64) []float64 {
				a := 3 / (1 + 2*k*3*t)
				return []float64{a, (3 - a) / 2}
			}},
		{"a pair of two kinds", []string{"A + B -> C"}, []float64{k}, []float64{1, 2, 0},
			func(t float64) []float64 {
				x := 2 * (1 - exp(-k*t)) / (2 - exp(-k*t))
				return []float64{1 - x, 2 - x, x}
			}},
		{"a product that helps", []string{"A + B -> 2 B"}, []float64{k}, []float64{0.99, 0.01},
			func(t float64) []float64 {
				b := 1 / (1 + 99*exp(-k*t))
				return []float64{1 - b, b}
			}},
		{"supply and loss", []string{"0 -> A", "A -> 0"}, []float64{k, l}, []float64{0},
			func(t float64) []float64 { return []float64{k / l * (1 - exp(-l*t))} }},
	} {
		w := build(t, c.steps, c.k...)
		times := grid(0, 40, 57)
		got, st, err := Solve(w, c.y0, times, Options{Rel: 1e-9})
		if err != nil {
			t.Fatalf("%s: %v", c.name, err)
		}
		worst := 0.0
		for i, x := range times {
			for j, v := range c.want(x) {
				worst = math.Max(worst, math.Abs(got[i][j]-v))
			}
		}
		t.Logf("%s: error %.1e in %d steps", c.name, worst, st.Steps)
		if worst > 2e-7 {
			t.Errorf("%s: the largest error is %.2e, want at most 2e-7", c.name, worst)
		}
	}
}

// The error of a run with a fixed step falls as the fifth power of the step, for a linear and for a curved law.
func TestOrderFive(t *testing.T) {
	for _, c := range []struct {
		step  string
		y0    []float64
		exact float64
	}{{"A -> B", []float64{1, 0}, math.Exp(-2)}, {"3 A -> B", []float64{1, 0}, 1 / math.Sqrt(13)}} {
		w := build(t, []string{c.step}, 1)
		var last float64
		for i, h := range []float64{0.1, 0.05, 0.025} {
			got, _, err := Solve(w, c.y0, []float64{0, 2}, Options{Fixed: h, Rel: 1e-13, Abs: 1e-15})
			if err != nil {
				t.Fatal(err)
			}
			e := math.Abs(got[1][0] - c.exact)
			if i > 0 {
				p := math.Log2(last / e)
				t.Logf("%s, h = %g: error %.2e, order %.2f", c.step, h, e, p)
				if p < 4.5 || p > 5.5 {
					t.Errorf("%s, h = %g: the order is %.2f, want 5", c.step, h, p)
				}
			}
			last = e
		}
	}
}

// forced is y' = -k (y - cos t) - sin t with the solution cos t: a very fast mode on a slow curve.
type forced struct{ k float64 }

func (f forced) Dim() int                                  { return 1 }
func (f forced) F(t float64, y, dy []float64)              { dy[0] = -f.k*(y[0]-math.Cos(t)) - math.Sin(t) }
func (f forced) Jac(_ float64, _ []float64, J [][]float64) { J[0][0] = -f.k }

// A stiff equation takes few steps: an explicit method would need more than k t / 3 = 3 million.
func TestStiffForced(t *testing.T) {
	times := grid(0, 10, 100)
	got, st, err := Solve(forced{1e6}, []float64{1}, times, Options{Rel: 1e-8, Abs: 1e-8})
	if err != nil {
		t.Fatal(err)
	}
	for i, x := range times {
		if e := math.Abs(got[i][0] - math.Cos(x)); e > 1e-4 {
			t.Errorf("t = %g: the error is %.1e", x, e)
		}
	}
	if e := math.Abs(got[100][0] - math.Cos(10)); e > 1e-7 {
		t.Errorf("the error at the end is %.1e", e)
	}
	if st.Steps > 1000 {
		t.Errorf("%d steps, want at most 1000", st.Steps)
	}
	t.Logf("%+v", st)
}

// The problem of Robertson has rate constants from 0.04 to 3e7. The wanted values come from SciPy 1.18.1 (solve_ivp with
// the methods Radau, BDF and LSODA at a relative error of 1e-12, which agree with each other to 1e-10), and the sum of
// the three concentrations stays 1.
func TestRobertson(t *testing.T) {
	w := build(t, []string{"A -> B", "2 B -> B + C", "B + C -> A + C"}, 0.04, 3e7, 1e4)
	got, st, err := Solve(w, []float64{1, 0, 0}, []float64{0, 40, 4e5}, Options{Rel: 1e-9, Abs: 1e-16})
	if err != nil {
		t.Fatal(err)
	}
	for i, want := range [][]float64{nil, {0.71582706872, 9.1855347646e-6, 0.284163745744}, {0.004938274521, 1.984994088e-8, 0.995061705629}} {
		for j, v := range want {
			if e := math.Abs(got[i][j]/v - 1); e > 1e-7 {
				t.Errorf("row %d, species %d: %.11g, want %.11g", i, j, got[i][j], v)
			}
		}
		if s := got[i][0] + got[i][1] + got[i][2]; math.Abs(s-1) > 1e-13 {
			t.Errorf("row %d: the sum is 1 + %.1e", i, s-1)
		}
	}
	if st.Steps > 2000 {
		t.Errorf("%d steps, want at most 2000", st.Steps)
	}
	t.Logf("%+v", st)
}

// A step finds the time of an event from its polynomial: the half-life of a first-order reaction is ln 2/k.
func TestDense(t *testing.T) {
	w := build(t, []string{"A -> B"}, 0.3)
	half := 0.0
	_, err := Follow(w, []float64{1, 0}, 0, 40, Options{}, func(d *Dense) bool {
		if d.Y1[0] > 0.5 {
			return true
		}
		lo, hi := d.T0, d.T1
		for range 60 {
			if m := (lo + hi) / 2; d.At(m)[0] > 0.5 {
				lo = m
			} else {
				hi = m
			}
		}
		half = lo
		return false
	})
	if err != nil {
		t.Fatal(err)
	}
	if e := math.Abs(half - math.Ln2/0.3); e > 1e-6 {
		t.Errorf("the half-life is %.9g, want %.9g", half, math.Ln2/0.3)
	}
}

// Jac agrees with differences of F, also for a species on both sides and for a square.
func TestJacobian(t *testing.T) {
	w := build(t, []string{"2 A + B -> 3 C", "C + B -> A + B", "0 -> A", "3 C -> 0"}, 1.7, 0.4, 0.2, 0.9)
	c := []float64{0.7, 1.3, 0.4}
	J := square(3)
	w.Jac(0, c, J)
	up, down := make([]float64, 3), make([]float64, 3)
	for j := range c {
		const h = 1e-5
		x := c[j]
		c[j] = x + h
		w.F(0, c, up)
		c[j] = x - h
		w.F(0, c, down)
		c[j] = x
		for i := range c {
			if d := (up[i] - down[i]) / (2 * h); math.Abs(d-J[i][j]) > 1e-8 {
				t.Errorf("J[%d][%d] = %.9g, the difference gives %.9g", i, j, J[i][j], d)
			}
		}
	}
}

func TestAdd(t *testing.T) {
	w := build(t, []string{"H2 + I2 -> 2 HI", "A + A -> B"}, 1, 2)
	if len(w.Species) != 5 || w.Index("HI") != 2 || w.Index("X") != -1 {
		t.Fatalf("species %v", w.Species)
	}
	if s := w.Steps[1]; len(s.In) != 1 || s.In[0].N != 2 {
		t.Errorf("A + A is %v, want 2 A", s.In)
	}
	for _, bad := range []string{"A B", "2 -> B", "A + -> B", "0 A -> B", "x A -> B", "-1 A -> B", "2A -> B", "A -> "} {
		if err := (&Network{}).Add(bad, 1); err == nil {
			t.Errorf("%q: no error", bad)
		}
	}
	for _, k := range []float64{-1, math.NaN(), math.Inf(1)} {
		if err := (&Network{}).Add("A -> B", k); err == nil {
			t.Errorf("k = %g: no error", k)
		}
	}
}

func TestSolveErrors(t *testing.T) {
	w := build(t, []string{"A -> B"}, 1)
	for _, c := range []struct{ y0, times []float64 }{
		{[]float64{1}, []float64{0, 1}}, {[]float64{1, 0}, nil}, {[]float64{1, 0}, []float64{0, 1, 1}},
	} {
		if _, _, err := Solve(w, c.y0, c.times, Options{}); err == nil {
			t.Errorf("%v %v: no error", c.y0, c.times)
		}
	}
	if _, _, err := Solve(w, []float64{1, 0}, []float64{0, 1}, Options{Max: 2}); err == nil {
		t.Error("a run of 2 steps at most: no error")
	}
	if got, _, err := Solve(w, []float64{1, 0}, []float64{3}, Options{}); err != nil || got[0][0] != 1 {
		t.Errorf("one time: %v %v", got, err)
	}
}
