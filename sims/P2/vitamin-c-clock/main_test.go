package main

import (
	"bytes"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/P2/vitamin-c-clock/model"
)

// The command gives the files of out/ again, so out/ is what this program writes with its default values.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"curve-2019.csv", "curve-2025.csv", "readings-simulated.csv", "summary.json"} {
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

// The plan stays inside the limits of style/materials.yaml for one reader and one run, at the level of the volume.
func TestLimits(t *testing.T) {
	var v, i, p float64
	for n, g := range plan {
		v, i, p = v+g.V, i+g.I, p+g.P
		if w := total/2 - g.V - g.I; w < 0 {
			t.Errorf("glass %d: cup A holds more than half of the glass", n+1)
		}
		if g.T > 50 {
			t.Errorf("glass %d: %g °C, and the limit for warm water is 50", n+1, g.T)
		}
		if c := g.Clock(model.Law2019); c.C0 < 1.2*c.B0 {
			t.Errorf("glass %d: %.2f mmol/L of vitamin C for %.2f of iodine", n+1, c.C0, c.B0)
		}
	}
	if len(plan) != 14 {
		t.Fatalf("%d glasses, want 14", len(plan))
	}
	// 45 mL of iodine stock hold 4.5 mL of tincture; the limit is 5 mL. Some stock stays in the syringe.
	if i > 42 {
		t.Errorf("%.1f mL of iodine stock, and the lab makes 45", i)
	}
	if p > 250 {
		t.Errorf("%.1f mL of peroxide, the limit is 250", p)
	}
	if v > 100 {
		t.Errorf("%.1f mL of vitamin C stock: half of the 200 mL must stay for the waste", v)
	}
}

// With no scatter the steps of the page give back what the program put in.
func TestAnalyse(t *testing.T) {
	for _, l := range laws {
		exact := make([]float64, len(plan))
		for i, g := range plan {
			var err error
			if exact[i], err = g.Clock(l.law).Switch(); err != nil {
				t.Fatal(err)
			}
		}
		r, _, err := analyse(exact, 0.1)
		if err != nil {
			t.Fatal(err)
		}
		wantI, wantP := 2.0, 0.0
		if l.law == model.Law2025 {
			wantI, wantP = 1, 1
		}
		b0 := plan[0].Clock(l.law).B0
		if math.Abs(r.OrderI-wantI) > 0.03 || math.Abs(r.OrderP-wantP) > 0.03 || math.Abs(r.Ea-56) > 0.1 ||
			math.Abs(r.B0/b0-1) > 0.05 || math.Abs(r.Measured/r.Predicted-1) > 0.01 {
			t.Errorf("law of %s: %+v", l.name, r)
		}
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{}, {"-out", t.TempDir(), "-c0", "1"}, {"-out", t.TempDir(), "-p0", "2"}, {"-out", t.TempDir(), "-runs", "1"},
		{"-out", t.TempDir(), "-scatter", "0"}, {"-out", t.TempDir(), "-t", "-300"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
