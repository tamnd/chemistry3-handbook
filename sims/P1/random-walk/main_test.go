package main

import (
	"bytes"
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"
)

// The commands of README.md give the files of out/ again.
func TestOutput(t *testing.T) {
	for folder, args := range map[string][]string{"fair": nil, "drift": {"-right", "0.55"}} {
		dir := t.TempDir()
		if err := run(append(args, "-out", dir), io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, name := range []string{"paths.csv", "spread.csv", "places.csv", "column.csv", "summary.json"} {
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

// The run of README.md: the mean square is the number of steps within 2 percent, and the half height is that of the
// formula within four standard errors.
func TestPlan(t *testing.T) {
	b, err := os.ReadFile("out/fair/summary.json")
	if err != nil {
		t.Fatal(err)
	}
	var s map[string]any
	if err := json.Unmarshal(b, &s); err != nil {
		t.Fatal(err)
	}
	f := func(name string) float64 { return s[name].(float64) }
	if math.Abs(f("mean_square")/f("steps")-1) > 0.02 || f("walkers") != 10000 {
		t.Errorf("mean square %g after %g steps", f("mean_square"), f("steps"))
	}
	if math.Abs(f("half_height_um")-f("half_height_law_um")) > 4*f("half_height_error_um") {
		t.Errorf("half height %g, want %g", f("half_height_um"), f("half_height_law_um"))
	}
}

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{}, {"-out", dir, "-steps", "0"}, {"-out", dir, "-walkers", "1"}, {"-out", dir, "-right", "2"},
		{"-out", dir, "-radius", "0"}, {"-out", dir, "-excess", "-1"}, {"-out", dir, "-t", "-300"}, {"-out", dir, "-step", "NaN"}, {"-out", dir, "-long", "0"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
