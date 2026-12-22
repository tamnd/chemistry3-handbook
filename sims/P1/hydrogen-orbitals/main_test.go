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
	"1s":      nil,
	"2s":      {"-n", "2"},
	"2p":      {"-n", "2", "-l", "1"},
	"3d":      {"-n", "3", "-l", "2"},
	"helium":  {"-charge", "2", "-mass", "7294.29954171"},
	"soft-2s": {"-n", "2", "-soft", "30"},
}

// The commands of README.md give the files of out/ again.
func TestOutput(t *testing.T) {
	for folder, args := range runs {
		dir := t.TempDir()
		if err := run(append(slices.Clone(args), "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"levels.csv", "radial.csv", "dots.csv", "summary.json"} {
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

// The numbers of the plan for hydrogen: -13.598 eV, a peak at 52.9 pm and 32.3 percent inside the Bohr radius. For a charge
// of 2 the level is four times as deep and the peak at half the distance, but for the mass of the nucleus.
func TestPlan(t *testing.T) {
	read := func(args ...string) (s struct {
		Energy float64 `json:"energy_ev"`
		Peak   float64 `json:"peak_pm"`
		Inside float64 `json:"inside_bohr_radius"`
		Nodes  int
	}) {
		dir := t.TempDir()
		if err := run(append(args, "-top", "1", "-dots", "0", "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		b, err := os.ReadFile(filepath.Join(dir, "summary.json"))
		if err != nil {
			t.Fatal(err)
		}
		if err := json.Unmarshal(b, &s); err != nil {
			t.Fatal(err)
		}
		return s
	}
	h := read()
	if math.Abs(h.Energy+13.598) > 0.001 || math.Abs(h.Peak-52.9) > 0.1 || math.Abs(h.Inside-0.323) > 0.002 || h.Nodes != 0 {
		t.Errorf("1s: %+v", h)
	}
	if x := read("-mass", "0"); math.Abs(x.Energy+13.6057) > 0.0001 {
		t.Errorf("a nucleus that cannot move: %g eV", x.Energy)
	}
	he := read(runs["helium"]...)
	if q := he.Energy / h.Energy; math.Abs(q-4*(1+1/proton)/(1+1/7294.29954171)) > 1e-4 || math.Abs(h.Peak/he.Peak-2) > 0.002 {
		t.Errorf("charge 2: %+v", he)
	}
}

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{}, {"-out", dir, "-n", "0"}, {"-out", dir, "-l", "1"}, {"-out", dir, "-m", "1"}, {"-out", dir, "-charge", "0"},
		{"-out", dir, "-mass", "-1"}, {"-out", dir, "-soft", "-1"}, {"-out", dir, "-top", "11"}, {"-out", dir, "-points", "3"}, {"-out", dir, "-dots", "-1"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
