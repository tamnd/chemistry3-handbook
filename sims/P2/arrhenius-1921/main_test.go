package main

import (
	"bytes"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

const data = "../../../data/P2/daniels-johnston-1921/extract"

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.6g, want %.6g +- %.2g", what, got, want, tol)
	}
}

// The command gives the files of out/ again, so out/ is what this program writes with its default values.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-data", data, "-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"run-26.csv", "run-11.csv", "fourteen-runs.csv", "arrhenius.csv", "leave-one-out.csv", "summary.json"} {
		got, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		want, err := os.ReadFile(filepath.Join("out", name))
		if err != nil {
			t.Fatal(err)
		}
		if !bytes.Equal(got, want) {
			t.Errorf("%s differs from out/%s: run the command of README.md again", name, name)
		}
	}
}

func points(t *testing.T) []point {
	t.Helper()
	rows, err := readTable(filepath.Join(data, "rate-constants.csv"), "T_C", "T_K", "k_per_s")
	if err != nil {
		t.Fatal(err)
	}
	var p []point
	for _, r := range rows {
		p = append(p, point{r[0], r[1], r[2]})
	}
	if len(p) != 6 {
		t.Fatalf("%d temperatures, want 6", len(p))
	}
	return p
}

// The six temperatures give the activation energy of the authors within one standard error.
func TestPaper(t *testing.T) {
	p := points(t)
	f, err := arrhenius(p)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "Ea", f.Ea, 103.1, 0.05)
	near(t, "error of Ea", f.EaErr, 0.5, 0.05)
	near(t, "Ea against the authors", f.Ea, eaAuthors, f.EaErr)
	// 0 °C from the other five. The value of the paper is inside one standard error.
	k, factor, err := predict(p[:5], p[5].T)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "k at 0 °C", k, 7.5e-7, 0.05e-7)
	near(t, "ln of measured over predicted", math.Log(p[5].K/k), 0, math.Log(factor))
}

// The averages of k that the program uses are those of the paper, for a second. One run of Table VI does not agree with
// its average, and the value of Table II does: a misprint.
func TestTables(t *testing.T) {
	rows, err := readTable(filepath.Join(data, "table-6.csv"), "T_C", "k_per_min", "average")
	if err != nil {
		t.Fatal(err)
	}
	p := points(t)
	var s stat.Sample
	bad := 0
	at := 0
	for _, r := range rows {
		if r[2] == 0 && r[0] != 0 {
			s.Add(r[1])
			continue
		}
		if s.N > 0 && math.Abs(s.Mean()/r[1]-1) > 0.01 {
			bad++
			near(t, "temperature of the misprint", r[0], 25, 0)
			near(t, "average with 0.00201", s.Mean()+(0.00201-0.00801)/float64(s.N), r[1], 0.00001)
		}
		near(t, "k for a second", p[at].K*60/r[1], 1, 0.001)
		at++
		s = stat.Sample{}
	}
	if bad != 1 || at != 6 {
		t.Errorf("%d misprints and %d temperatures, want 1 and 6", bad, at)
	}
}

func TestRuns(t *testing.T) {
	for _, r := range []struct {
		name          string
		k, err, miss1 float64
	}{{"run-26.csv", 0.0900, 0.0003, 0.0002}, {"run-11.csv", 0.00737, 0.00006, 0.0013}} {
		x, c, _, err := readRun(filepath.Join(data, r.name))
		if err != nil {
			t.Fatal(err)
		}
		o, err := compare(x, c)
		if err != nil {
			t.Fatal(err)
		}
		near(t, r.name+" k", -o.ln.B, r.k, r.k*0.001)
		near(t, r.name+" error of k", o.ln.ErrB, r.err, r.err*0.05)
		if o.missLn > r.miss1 || o.missInv < 50*o.missLn {
			t.Errorf("%s: ln misses %.5f, 1/c misses %.5f", r.name, o.missLn, o.missInv)
		}
		near(t, r.name+" order", o.order.B, 1, 0.1)
	}
	rows, err := readTable(filepath.Join(data, "table-2-averages.csv"), "T_C", "run", "Pi_mmHg", "k_e3_per_min")
	if err != nil {
		t.Fatal(err)
	}
	l, err := betweenRuns(rows)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "order between the runs", 1+l.B, 1, 0.1)
}

// Data with a known answer come back: exact ones to rounding, and ones with scatter with an error that is right.
func TestKnownAnswer(t *testing.T) {
	const ea, lnA = 80.0, 25.0
	made := func(scatter float64, run uint64) []point {
		r := stat.Rand(1921, run)
		var p []point
		for _, c := range []float64{0, 15, 25, 35, 45, 55, 65} {
			k := c + 273.15
			p = append(p, point{c, k, math.Exp(lnA - ea*1000/(gas*k) + scatter*r.NormFloat64())})
		}
		return p
	}
	f, err := arrhenius(made(0, 0))
	if err != nil {
		t.Fatal(err)
	}
	near(t, "Ea", f.Ea, ea, 1e-9)
	near(t, "ln A", f.LnA, lnA, 1e-9)
	var s, e2 stat.Sample
	for i := range uint64(4000) {
		f, _ := arrhenius(made(0.05, i))
		s.Add(f.Ea)
		e2.Add(f.EaErr * f.EaErr)
	}
	near(t, "mean of Ea", s.Mean(), ea, 4*s.Err())
	near(t, "the stated error over the spread", math.Sqrt(e2.Mean())/s.SD(), 1, 0.06)

	// A run of order one and a run of order two.
	var x, one, two []float64
	for i := range 20 {
		x = append(x, float64(i))
		one = append(one, 300*math.Exp(-0.05*float64(i)))
		two = append(two, 300/(1+0.05*float64(i)))
	}
	a, err := compare(x, one)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "k", -a.ln.B, 0.05, 1e-12)
	near(t, "order one", a.order.B, 1, 1e-3)
	b, err := compare(x, two)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "order two", b.order.B, 2, 0.01)
	if b.missInv > 1e-12 || b.missLn < 1e-3 {
		t.Errorf("order two: ln misses %g, 1/c misses %g", b.missLn, b.missInv)
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{}, {"-out", t.TempDir()}, {"-data", data, "-out", t.TempDir(), "-leave", "12"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
	var b bytes.Buffer
	if err := run([]string{"-data", data, "-out", t.TempDir(), "-leave", "0"}, &b); err != nil {
		t.Fatal(err)
	}
	if !bytes.Contains(b.Bytes(), []byte("0 °C, left out: the line gives k = 7.51e-07")) {
		t.Errorf("-leave 0 gives\n%s", b.String())
	}
}
