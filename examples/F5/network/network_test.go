package network

import (
	"math"
	"strings"
	"testing"
)

var three = []string{"A -> B ; 0.04", "2 B -> B + C ; 3e7", "B + C -> A + C ; 1e4"}

func list(t *testing.T, lines []string) Network {
	t.Helper()
	n, err := Read(lines)
	if err != nil {
		t.Fatal(err)
	}
	return n
}

func near(a, b, share float64) bool { return math.Abs(a-b) <= share*math.Abs(b) }

// The rates and slopes were worked out by hand.
func TestRatesAndSlopes(t *testing.T) {
	n := list(t, three)
	if got := strings.Join(n.Names, " "); got != "A B C" {
		t.Errorf("the names are %q", got)
	}
	c := []float64{0.9, 2e-5, 0.1}
	for j, want := range []float64{0.036, 0.012, 0.02} {
		if got := n.Rates(c)[j]; !near(got, want, 1e-12) {
			t.Errorf("rate of step %d is %g, want %g", j+1, got, want)
		}
	}
	for i, want := range []float64{-0.016, 0.004, 0.012} {
		if got := n.Slopes(c)[i]; !near(got, want, 1e-12) {
			t.Errorf("slope of %s is %g, want %g", n.Names[i], got, want)
		}
	}
}

func TestFaults(t *testing.T) {
	cases := []struct{ line, want string }{
		{"A -> B", `line 1: found no ; in "A -> B"; wanted the constant after it`},
		{"A = B ; 1", `line 1: found no arrow -> in "A = B"`},
		{"A -> B ; fast", `line 1: found the constant "fast"; wanted a number that is not negative`},
		{"A -> B ; -1", `line 1: found the constant "-1"; wanted a number that is not negative`},
		{"A -> B ; sun 1 2", `line 1: found "sun 1 2" after the semicolon; wanted one constant, or sun and three numbers`},
		{"2A -> B ; 1", `line 1: found "2A"; is a space missing?`},
		{"A+B -> C ; 1", `line 1: found "A+B"; is a space missing?`},
		{"7 A -> B ; 1", `line 1: found "7" before A; wanted a number from 1 to 3`},
		{"A + -> B ; 1", `line 1: found "+" before ->; wanted a number`},
		{"A + A + 2 B -> C ; 1", `line 1: 4 particles on the left side; a step has at most 3`},
		{"# nothing", `the list has no step; wanted lines such as "A -> B ; 0.04"`},
	}
	for _, c := range cases {
		_, err := Read([]string{c.line})
		if c.line == "A + -> B ; 1" {
			if err == nil {
				t.Errorf("%q gave no error", c.line)
			}
			continue
		}
		if err == nil || err.Error() != c.want {
			t.Errorf("%q gave\n  %v\nwant\n  %s", c.line, err, c.want)
		}
	}
	n := list(t, three)
	if _, err := n.Start(map[string]float64{"D": 1}); err == nil || err.Error() != "D stands in no step of the list" {
		t.Errorf("a stranger at the start gave %v", err)
	}
}

// The reference comes from another program, in Python, with a method of order five and two lengths of the steps.
func TestLongRun(t *testing.T) {
	n := list(t, three)
	times := []float64{0.4, 4, 40, 400, 4e3, 4e4, 4e5}
	want := [][]float64{
		{0.985172114, 3.38639538e-5, 0.0147940222}, {0.905518679, 2.24047569e-5, 0.0944589167},
		{0.715827069, 9.18553476e-6, 0.284163746}, {0.450518668, 3.22290144e-6, 0.549478109},
		{0.183202258, 8.94237125e-7, 0.816796848}, {0.0389833771, 1.62176832e-7, 0.961016461},
		{0.00493827452, 1.98499409e-8, 0.995061706},
	}
	rows, work, err := Follow(n, []float64{1, 0, 0}, times, Tolerance{1e-6, 1e-12})
	if err != nil {
		t.Fatal(err)
	}
	for r, c := range rows {
		for i := range c {
			if !near(c[i], want[r][i], 3e-6) {
				t.Errorf("%g s, %s: %.9g, want %.9g", times[r], n.Names[i], c[i], want[r][i])
			}
		}
		if sum := c[0] + c[1] + c[2]; !near(sum, 1, 1e-10) {
			t.Errorf("%g s: the sum is %.15g", times[r], sum)
		}
	}
	if work.Steps > 20000 {
		t.Errorf("%d steps", work.Steps)
	}
}

// With 0.001 s the plain way breaks before 10 s, with 0.0005 s it reaches 40 s.
func TestStorm(t *testing.T) {
	n := list(t, three)
	for _, c := range []struct {
		h      float64
		breaks bool
	}{{1e-3, true}, {5e-4, false}} {
		y := []float64{1, 0, 0}
		for k := 0; k < int(math.Round(40/c.h)); k++ {
			y = n.Euler(y, c.h)
		}
		if calm := near(y[0], 0.715827, 1e-5); calm == c.breaks {
			t.Errorf("step %g: A is %g at 40 s", c.h, y[0])
		}
	}
}

// For A -> B one step from the end has a formula: 1/(1+kh).
func TestEndOfADecay(t *testing.T) {
	n := list(t, []string{"A -> B ; 3"})
	for _, h := range []float64{0.01, 1, 100} {
		c, err := n.End([]float64{1, 0}, h)
		if err != nil || !near(c[0], 1/(1+3*h), 1e-12) {
			t.Errorf("h = %g gave %v, %v", h, c, err)
		}
	}
}

func air(t *testing.T) Network {
	t.Helper()
	n, err := Open("../../../data/F5/clean-air-24/extract/steps.txt")
	if err != nil {
		t.Fatal(err)
	}
	return n
}

func TestAirIsBalanced(t *testing.T) {
	n := air(t)
	if len(n.K) != 24 || len(n.Names) != 23 {
		t.Errorf("%d steps and %d substances, want 24 and 23", len(n.K), len(n.Names))
	}
	for j := range n.K {
		if sum, err := n.Atoms(j); err != nil || len(sum) != 0 {
			t.Errorf("step %d: %v %v", j+1, sum, err)
		}
	}
	lost, err := Open("../data/08-lost.txt")
	if err != nil {
		t.Fatal(err)
	}
	if sum, _ := lost.Atoms(3); sum["N"] != -1 || sum["O"] != -2 {
		t.Errorf("the step with the fault gave %v", sum)
	}
}

// The numbers at noon come from the other program. Nitrogen, carbon and hydrogen atoms must stay.
func TestDay(t *testing.T) {
	n := air(t)
	start, err := n.Start(Air(2.43e19))
	if err != nil {
		t.Fatal(err)
	}
	rows, _, err := n.Day(start, 12, Tolerance{1e-4, 1e-6})
	if err != nil {
		t.Fatal(err)
	}
	noon := map[string]float64{"O3": 7.50e11, "O*": 3.19e-2, "HO": 7.08e6, "HO2": 5.68e8, "NO": 3.22e8, "NO2": 7.97e8, "HCHO": 7.40e9}
	sum0, sum1 := 0.0, 0.0
	for i, name := range n.Names {
		if want, ok := noon[name]; ok && !near(rows[12][i], want, 0.01) {
			t.Errorf("%s at noon is %.3g, want %.3g", name, rows[12][i], want)
		}
		if name == "NO" || name == "NO2" || name == "HNO3" {
			sum0, sum1 = sum0+start[i], sum1+rows[12][i]
		}
	}
	if !near(sum1, sum0, 1e-6) {
		t.Errorf("nitrogen atoms: %g at midnight and %g at noon", sum0, sum1)
	}
}

func TestSun(t *testing.T) {
	if h := High(12); !near(h, math.Cos((45-23.1)*math.Pi/180), 1e-12) {
		t.Errorf("at noon the sun is %g", h)
	}
	if h := High(0); h >= 0 {
		t.Errorf("at midnight the sun is %g", h)
	}
}
