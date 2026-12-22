package main

import (
	"bytes"
	"encoding/json"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/P2/collide/model"
)

// The command gives the files of out/ again, so out/ is what this program writes with its default values. In them the
// slope of ln k returns the barrier to 5 percent, with A and B kept and with A and B used up, and the orders are 1.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"arrhenius.csv", "decay.csv", "orders.csv", "small-box.csv", "speeds.csv", "summary.json"} {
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
	raw, err := os.ReadFile(filepath.Join(dir, "summary.json"))
	if err != nil {
		t.Fatal(err)
	}
	var sum map[string]any
	if err := json.Unmarshal(raw, &sum); err != nil {
		t.Fatal(err)
	}
	for key, want := range map[string]float64{"Ea_steady_kJ_mol": model.Ea, "Ea_used_up_kJ_mol": model.Ea, "order_A": 1, "order_B": 1} {
		if got, _ := sum[key].(float64); math.Abs(got/want-1) > 0.05 {
			t.Errorf("%s is %g, want %g to 5 percent", key, got, want)
		}
	}
}

func TestFlags(t *testing.T) {
	for _, args := range [][]string{{}, {"-out", t.TempDir(), "-n", "10"}, {"-out", t.TempDir(), "-ea", "0"}, {"-out", t.TempDir(), "-ea", "100"},
		{"-out", t.TempDir(), "-t", "-1"}, {"-out", t.TempDir(), "-cover", "0.7"}, {"-out", t.TempDir(), "-cover", "0"}, {"-out", t.TempDir(), "-events", "1"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
