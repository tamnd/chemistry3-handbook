package kin

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// check compares the counts of one species over many runs with an exact law: the mean and the variance to 4 standard
// errors, and the whole distribution by chi^2.
func check(t *testing.T, name string, got []int, law []float64) {
	t.Helper()
	var s stat.Sample
	hist := make([]int, len(law))
	for _, n := range got {
		s.Add(float64(n))
		if n >= len(law) {
			t.Fatalf("%s: a count of %d is outside the law", name, n)
		}
		hist[n]++
	}
	var mean, v2, v4 float64
	for n, p := range law {
		mean += p * float64(n)
	}
	for n, p := range law {
		d := float64(n) - mean
		v2 += p * d * d
		v4 += p * d * d * d * d
	}
	runs := float64(len(got))
	if e := math.Sqrt(v2 / runs); math.Abs(s.Mean()-mean) > 4*e {
		t.Errorf("%s: the mean is %.4f, the law has %.4f and the standard error is %.4f", name, s.Mean(), mean, e)
	}
	if e := math.Sqrt((v4 - v2*v2) / runs); math.Abs(s.Var()-v2) > 4*e {
		t.Errorf("%s: the variance is %.4f, the law has %.4f and the standard error is %.4f", name, s.Var(), v2, e)
	}
	want := make([]float64, len(law))
	for i, p := range law {
		want[i] = p * runs
	}
	chi2, groups := stat.ChiSquare(hist, want)
	dof := float64(groups - 1)
	t.Logf("%s: mean %.4f (%.4f), variance %.4f (%.4f), chi^2 %.1f for %g", name, s.Mean(), mean, s.Var(), v2, chi2, dof)
	if chi2 > dof+4*math.Sqrt(2*dof) {
		t.Errorf("%s: chi^2 is %.1f for %g degrees of freedom", name, chi2, dof)
	}
}

// repeat gives the count of species i at the time end in many runs.
func repeat(t *testing.T, w *Network, n0 []int, size, end float64, i, runs int) []int {
	t.Helper()
	out := make([]int, runs)
	for r := range out {
		c, err := NewCounts(w, n0, size, stat.Rand(1976, uint64(r)))
		if err != nil {
			t.Fatal(err)
		}
		out[r] = c.Sample([]float64{end / 3, end})[1][i]
	}
	return out
}

func binomial(n int, p float64) []float64 {
	out := make([]float64, n+1)
	ln, _ := math.Lgamma(float64(n + 1))
	for k := range out {
		a, _ := math.Lgamma(float64(k + 1))
		b, _ := math.Lgamma(float64(n - k + 1))
		out[k] = math.Exp(ln - a - b + float64(k)*math.Log(p) + float64(n-k)*math.Log(1-p))
	}
	return out
}

const runs = 20000

// Decay: each of the 30 molecules is left at t with the chance e^(-kt), so the count is binomial.
func TestDecay(t *testing.T) {
	w := build(t, []string{"A -> B"}, 0.7)
	check(t, "decay", repeat(t, w, []int{30, 0}, 5, 1.5, 0, runs), binomial(30, math.Exp(-0.7*1.5)))
}

// Both ways: after a long time each molecule is A with the chance l/(k + l).
func TestBothWays(t *testing.T) {
	w := build(t, []string{"A -> B", "B -> A"}, 2, 1)
	check(t, "both ways", repeat(t, w, []int{24, 0}, 1, 12, 0, runs), binomial(24, 1.0/3))
}

// Supply and loss: from an empty volume the count has the law of Poisson with the mean k size (1 - e^(-lt))/l.
func TestSupplyAndLoss(t *testing.T) {
	w := build(t, []string{"0 -> A", "A -> 0"}, 3, 0.5)
	m := 3 * 2 * (1 - math.Exp(-0.5*2)) / 0.5
	law := make([]float64, 60)
	for n := range law {
		g, _ := math.Lgamma(float64(n + 1))
		law[n] = math.Exp(float64(n)*math.Log(m) - m - g)
	}
	check(t, "supply and loss", repeat(t, w, []int{0}, 2, 2, 0, runs), law)
}

// master is the set of equations for the chances P[n] of the number n of steps that "2 A -> B" has made, from the
// exact rates k n (n - 1)/size. It is linear and has an exact law for each time.
type master struct {
	a0      int
	k, size float64
}

func (m master) rate(n int) float64 {
	a := float64(m.a0 - 2*n)
	return m.k * a * (a - 1) / m.size
}
func (m master) Dim() int { return m.a0/2 + 1 }
func (m master) F(_ float64, p, dp []float64) {
	for n := range p {
		dp[n] = -m.rate(n) * p[n]
		if n > 0 {
			dp[n] += m.rate(n-1) * p[n-1]
		}
	}
}
func (m master) Jac(_ float64, _ []float64, J [][]float64) {
	for n := range J {
		clear(J[n])
		J[n][n] = -m.rate(n)
		if n > 0 {
			J[n][n-1] = m.rate(n - 1)
		}
	}
}

// A pair of the same kind: the law of the count of B comes from the master equation. The mean of the law differs from
// the smooth equation for few molecules, and that difference, 0.10, is 18 standard errors of these runs.
func TestPairs(t *testing.T) {
	const k, size, end = 0.8, 4.0, 0.5
	w := build(t, []string{"2 A -> B"}, k)
	m := master{12, k, size}
	p0 := make([]float64, m.Dim())
	p0[0] = 1
	p, _, err := Solve(m, p0, []float64{0, end}, Options{})
	if err != nil {
		t.Fatal(err)
	}
	// The chance that nothing has happened is known in closed form.
	if want := math.Exp(-k * 12 * 11 / size * end); math.Abs(p[1][0]-want) > 1e-10 {
		t.Fatalf("P[0] = %.12g, want %.12g", p[1][0], want)
	}
	got := repeat(t, w, []int{12, 0}, size, end, 1, runs)
	check(t, "pairs", got, p[1])
	mean := 0.0
	for n, q := range p[1] {
		mean += q * float64(n)
	}
	c0 := 12.0 / size
	smooth := size * (c0 - c0/(1+2*k*c0*end)) / 2
	if math.Abs(mean-smooth) < 0.05 {
		t.Errorf("the exact mean %.3f and the smooth equation %.3f should differ for 12 molecules", mean, smooth)
	}
	t.Logf("12 molecules: the exact mean is %.3f, the smooth equation gives %.3f", mean, smooth)
}

// The two steps from A take a share in proportion to their constants.
func TestShares(t *testing.T) {
	w := build(t, []string{"A -> B", "A -> C"}, 3, 1)
	check(t, "shares", repeat(t, w, []int{20, 0, 0}, 1, 100, 2, runs), binomial(20, 0.25))
}

// The path of a run does not depend on the times at which it is read.
func TestSampleTimes(t *testing.T) {
	w := build(t, []string{"A -> B", "B -> A"}, 1, 0.5)
	for r := range uint64(20) {
		few, _ := NewCounts(w, []int{40, 0}, 1, stat.Rand(3, r))
		many, _ := NewCounts(w, []int{40, 0}, 1, stat.Rand(3, r))
		a := few.Sample([]float64{1, 2})
		b := many.Sample(grid(0, 2, 200))
		if a[0][0] != b[100][0] || a[1][0] != b[200][0] {
			t.Errorf("run %d: %v and %v at two times, %v and %v on a fine grid", r, a[0], a[1], b[100], b[200])
		}
	}
}

// The same seed gives the same run, an empty pot stays as it is, and bad starts give an error.
func TestCounts(t *testing.T) {
	w := build(t, []string{"A + B -> C"}, 1)
	a := repeat(t, w, []int{50, 60, 0}, 40, 1, 2, 5)
	b := repeat(t, w, []int{50, 60, 0}, 40, 1, 2, 5)
	for i := range a {
		if a[i] != b[i] {
			t.Errorf("run %d gives %d and then %d", i, a[i], b[i])
		}
	}
	c, _ := NewCounts(w, []int{0, 3, 1}, 1, stat.Rand(1, 1))
	if r := c.Next(5); r != -1 || c.T != 5 {
		t.Errorf("no A: step %d at t = %g", r, c.T)
	}
	if _, err := NewCounts(w, []int{1, 1}, 1, nil); err == nil {
		t.Error("two counts for three species: no error")
	}
	if _, err := NewCounts(w, []int{1, -1, 0}, 1, nil); err == nil {
		t.Error("a negative count: no error")
	}
	if _, err := NewCounts(w, []int{1, 1, 0}, 0, nil); err == nil {
		t.Error("no volume: no error")
	}
}
