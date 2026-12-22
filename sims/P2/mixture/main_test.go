package main

import (
	"bytes"
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"slices"
	"testing"
)

var runs = map[string][]string{
	"n2o4":     nil,
	"from-no2": {"-start", "NO2=2"},
	"n2o4-5":   {"-p", "5"},
	"hi":       {"-r", "H2 + I2 = 2 HI", "-k", "618", "-start", "H2=1,I2=1"},
	"ammonia":  {"-r", "N2 + 3 H2 = 2 NH3", "-k", "0.18", "-start", "N2=1,H2=3", "-t", "226.85"},
}

// The commands of README.md give the files of out/ again.
func TestOutput(t *testing.T) {
	for folder, args := range runs {
		dir := t.TempDir()
		if err := run(append(slices.Clone(args), "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"extent.csv", "pressure.csv", "summary.json"} {
			got, err := os.ReadFile(filepath.Join(dir, name))
			if err != nil {
				t.Fatal(err)
			}
			want, err := os.ReadFile(filepath.Join("out", folder, name))
			if err != nil {
				t.Fatal(err)
			}
			if !bytes.Equal(got, want) {
				t.Errorf("%s differs from out/%s/%s: run the commands of README.md again", name, folder, name)
			}
		}
	}
}

// end runs the program and gives the amounts at the end.
func end(t *testing.T, args ...string) map[string]float64 {
	t.Helper()
	dir := t.TempDir()
	if err := run(append(args, "-out", dir), io.Discard); err != nil {
		t.Fatal(err)
	}
	b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var s struct {
		Substances []struct {
			Name string
			End  float64 `json:"end_mol"`
		}
	}
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	n := map[string]float64{}
	for _, x := range s.Substances {
		n[x.Name] = x.End
	}
	return n
}

// The examples of the plan: the part of N2O4 that splits is 0.19, 0.52 and 0.086 at 1, 0.1 and 5 bar from both sides, and
// 1 mol of each of H2 and I2 gives 1.85 mol of HI.
func TestPlan(t *testing.T) {
	for p, want := range map[string]float64{"1": 0.19, "0.1": 0.52, "5": 0.086} {
		a, b := end(t, "-p", p), end(t, "-p", p, "-start", "NO2=2")
		if math.Abs(a["NO2"]/2-want) > 0.005 || a["NO2"] != b["NO2"] {
			t.Errorf("%s bar: %g and %g mol of NO2", p, a["NO2"], b["NO2"])
		}
	}
	if x := end(t, runs["hi"]...)["HI"]; math.Abs(x-1.85) > 0.005 {
		t.Errorf("%g mol of HI", x)
	}
}

// Ammonia from nitrogen and three times as much hydrogen: with y as the part of ammonia in the gas, y/((1 - y)^2 p) is
// sqrt(27 K)/16, another road to the same end.
func TestAmmonia(t *testing.T) {
	for _, p := range []string{"1", "100"} {
		n := end(t, append(slices.Clone(runs["ammonia"]), "-p", p)...)
		y := n["NH3"] / (n["N2"] + n["H2"] + n["NH3"])
		bar := map[string]float64{"1": 1, "100": 100}[p]
		if got, want := y/((1-y)*(1-y)*bar), math.Sqrt(27*0.18)/16; math.Abs(got/want-1) > 1e-5 {
			t.Errorf("%s bar: %g, want %g", p, got, want)
		}
	}
}

// Two reactions, a solid and a solution go through the reader of the equations.
func TestReader(t *testing.T) {
	n := end(t, "-r", "A(aq) = B(aq)", "-k", "3", "-r", "A(aq) = C(aq)", "-k", "0.5", "-start", "A(aq)=4.5", "-v", "2")
	if math.Abs(n["A(aq)"]-1) > 1e-6 || math.Abs(n["C(aq)"]-0.5) > 1e-6 {
		t.Error(n)
	}
	n = end(t, "-r", "MX(s) = M+(aq) + X-(aq)", "-k", "1e-4", "-start", "MX(s)=1", "-v", "1")
	if math.Abs(n["M+(aq)"]-0.01) > 1e-8 || math.Abs(n["MX(s)"]-0.99) > 1e-6 {
		t.Error(n)
	}
}

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{}, {"-out", dir, "-p", "-1"}, {"-out", dir, "-p", "0"}, {"-out", dir, "-start", "N2O4"}, {"-out", dir, "-start", "N2O4=-1"},
		{"-out", dir, "-k", "2"}, {"-out", dir, "-r", "A = B", "-k", "0"}, {"-out", dir, "-r", "A B", "-k", "1"}, {"-out", dir, "-r", "A = x B", "-k", "1"},
		{"-out", dir, "-r", "A = B +C D", "-k", "1"}, {"-out", dir, "-r", "A = A", "-k", "1", "-start", "A=1"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
