package main

import (
	"bytes"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"
)

// peroxide is the cup of the chapter: 100 mL of 3 percent hydrogen peroxide.
var peroxide = Cup{N: 0.0882, DH: -94.66, K: 0.03, C: Water*100 + 15, Loss: 0.15, T0: 20, Room: 20}

// With no loss and no cup the water warms by the 20.0 K of the example, whatever the rate is.
func TestNoLoss(t *testing.T) {
	c := peroxide
	c.C, c.Loss = Water*100, 0
	for _, k := range []float64{0.01, 0.03, 0.3} {
		c.K = k
		s := c.Curve(40/k, 1, 0.5)
		got, want := s[len(s)-1].T-c.T0, 1000*94.66*0.0882/418
		if math.Abs(got-want) > 1e-6 {
			t.Errorf("k = %g: a rise of %.8f K, want %.8f", k, got, want)
		}
		if math.Round(10*got) != 200 {
			t.Errorf("k = %g: a rise of %.2f K, and the chapter has 20.0", k, got)
		}
	}
}

// The energy in the water and the cup and the energy that went into the room are the heat of the reaction.
func TestEnergy(t *testing.T) {
	for _, loss := range []float64{0.05, 0.15, 0.8} {
		c := peroxide
		c.Loss = loss
		for i, s := range c.Curve(3600, 10, 0.5) {
			heat := -1000 * c.DH * s.Extent
			if sum := c.C*(s.T-c.T0) + s.Lost; math.Abs(sum-heat) > 1e-6*heat {
				t.Fatalf("loss %g, reading %d: %.6f J of %.6f J", loss, i, sum, heat)
			}
		}
	}
}

// The curve follows the exact solution, also when the cup starts warmer than the room, and half the step divides the
// error by about 16, as it must for a method of the fourth order.
func TestExact(t *testing.T) {
	c := peroxide
	c.T0 = 26
	worst := func(step float64) (e float64) {
		for i, s := range c.Curve(360, 10, step) {
			e = math.Max(e, math.Abs(s.T-c.Exact(float64(10*i))))
		}
		return e
	}
	if e := worst(0.5); e > 1e-8 {
		t.Errorf("an error of %g K with steps of 0.5 s", e)
	}
	if q := worst(10) / worst(5); q < 13 || q > 20 {
		t.Errorf("half the step divides the error by %.1f, want about 16", q)
	}
}

// For a fast reaction the line gives back the enthalpy that went in within 2 percent, and the highest temperature does
// not come so close when the lid is bad. When the reaction still runs at the first reading of the line, the line fails.
func TestDrawBack(t *testing.T) {
	line := func(c Cup) float64 {
		times, temps := make([]float64, 37), make([]float64, 37)
		for i, s := range c.Curve(360, 10, 0.5) {
			times[i], temps[i] = float64(10*i), s.T
		}
		l, err := DrawBack(times, temps, 180)
		if err != nil {
			t.Fatal(err)
		}
		return c.Enthalpy(l.A-c.T0) / c.DH
	}
	for _, loss := range []float64{0, 0.05, 0.15, 0.3} {
		for _, k := range []float64{0.03, 0.1} {
			c := peroxide
			c.Loss, c.K = loss, k
			if r := line(c); math.Abs(r-1) > 0.02 {
				t.Errorf("loss %g, k %g: the line gives %.3f of the enthalpy", loss, k, r)
			}
		}
	}
	early := peroxide
	early.K = 0.01
	if r := line(early); r > 0.8 {
		t.Errorf("the reaction still runs on the line, and it gives %.3f of the enthalpy, want much too little", r)
	}
	cold := peroxide
	cold.DH = 25.69
	if r := line(cold); math.Abs(r-1) > 0.02 {
		t.Errorf("a cup that cools: the line gives %.3f of the enthalpy", r)
	}
	if _, err := DrawBack([]float64{0, 10}, []float64{20, 21}, 0); err == nil {
		t.Error("two readings must give an error")
	}
}

// The command gives the files of out/ again, so out/ is what this program writes with its default values.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"curve.csv", "sweep.csv", "summary.json"} {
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

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{}, {"-out", dir, "-n", "0"}, {"-out", dir, "-loss", "-1"}, {"-out", dir, "-step", "0"}, {"-out", dir, "-from", "355"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v must give an error", args)
		}
	}
}
