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

// plan is the run of the chapter: 60 mA for 600 s at 25 °C and 1 bar.
var (
	plan   = Run{Current: 0.060, Fall: 0.08, Time: 600, T: 298.15, P: 100}
	errors = Errors{Meter: 0.02, Digit: 0.0003, Time: 2, V: 0.1, T: 2, P: 1}
)

// With no error the analysis gives back the number that went in, for each current, time, temperature and pressure.
func TestExact(t *testing.T) {
	for _, r := range []Run{plan, {0.100, 0, 360, 278.15, 95}, {0.050, 0.3, 700, 300, 103}} {
		x := r.Read(Errors{}, 0, stat.Rand(1, 0))
		if got := x.Result(false); math.Abs(got/NA-1) > 1e-12 {
			t.Errorf("%+v: %.12e, want %.12e", r, got, NA)
		}
	}
}

// The numbers of the example, by hand: 36.0 C, 1.866e-4 mol, 4.62 mL dry and 4.78 mL over water.
func TestExample(t *testing.T) {
	n := plan.Moles(plan.Time)
	for _, c := range []struct {
		what            string
		got, want, half float64
	}{
		{"moles", n * 1e4, 1.866, 0.0005},
		{"dry volume", 1000 * n * Molar, 4.62, 0.007},
		{"volume over water", plan.Volume(n), 4.78, 0.006},
		{"vapour at 25 °C", Vapour(298.15), 3.17, 0.005},
		{"vapour at 20 °C", Vapour(293.15), 2.34, 0.005},
		{"molar volume", Molar, 24.79, 0.005},
		{"a reading of 4.8 mL", Reading{0.060, 600, 4.8, 298.15, 100}.Result(false) / 1e23, 5.99, 0.01},
	} {
		if math.Abs(c.got-c.want) > c.half {
			t.Errorf("%s: %.5g, want %.4g", c.what, c.got, c.want)
		}
	}
}

// The charge of the log is the charge of the run, when nobody makes an error.
func TestLog(t *testing.T) {
	sum := 0.0
	for _, i := range plan.Log(Errors{}, stat.Rand(1, 0)) {
		sum += i * plan.Time / Readings
	}
	if math.Abs(sum-36) > 1e-12 {
		t.Errorf("a charge of %.15g C, want 36", sum)
	}
}

// The spread of many kitchens is the root of the sum of the squares, and the budget is the one by hand: 0.1/4.78 for the
// volume, 2 percent for the meter, 2/600 for the time, 1/96.8 for the pressure.
func TestBudget(t *testing.T) {
	v, c, s, k, p, all := plan.Budget(errors)
	for i, x := range [][2]float64{{v, 0.1 / 4.777}, {c, 0.02}, {s, 2.0 / 600}, {p, 1 / 96.83}, {k, 0.0106}} {
		if math.Abs(x[0]-x[1]) > 2e-4 {
			t.Errorf("line %d of the budget is %.5f, want %.5f", i, x[0], x[1])
		}
	}
	var got stat.Sample
	for i := range 10000 {
		got.Add(plan.Read(errors, 0, stat.Rand(9, uint64(i))).Result(false))
	}
	if spread := got.SD() / got.Mean(); math.Abs(spread-all) > 0.001 {
		t.Errorf("a spread of %.4f, and the budget gives %.4f", spread, all)
	}
	if off := got.Mean()/NA - 1; math.Abs(off) > 0.002 {
		t.Errorf("the mean is off by %.4f", off)
	}
}

// One reader forgets the vapour: the result is too small by the part of the vapour in the pressure. Lost gas makes the
// result too large.
func TestOneWay(t *testing.T) {
	x := plan.Read(Errors{}, 0, stat.Rand(1, 0))
	if off := x.Result(true)/NA - 1; math.Abs(off+Vapour(plan.T)/plan.P) > 1e-12 {
		t.Errorf("no vapour: off by %.5f", off)
	}
	if r := plan.Read(Errors{}, 0.10, stat.Rand(1, 0)).Result(false) / NA; math.Abs(r-1/0.9) > 1e-12 {
		t.Errorf("a tenth of the gas lost: %.5f of the constant, want %.5f", r, 1/0.9)
	}
}

// The water takes no more than it can hold, and less after a wait.
func TestWater(t *testing.T) {
	w := Water{Full: 1.95e-5, Time: 300}
	if w.Taken(0) != 0 || w.Taken(1e6) != w.Full || w.Taken(900)-w.Taken(300) >= w.Taken(600) {
		t.Error("the water does not fill as it must")
	}
}

// The command gives the files of out/ again, so out/ is what this program writes with its default values.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"fill.csv", "current.csv", "tables.csv", "ten.csv", "summary.json"} {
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

// The limits of the lab hold for the program too: at most 100 mA and 5 mL.
func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{}, {"-out", dir, "-current", "120"}, {"-out", dir, "-current", "100"}, {"-out", dir, "-time", "0"}, {"-out", dir, "-temp", "40"}, {"-out", dir, "-volume", "-1"}, {"-out", dir, "-tables", "3"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v must give an error", args)
		}
	}
}
