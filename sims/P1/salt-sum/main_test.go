package main

import (
	"bytes"
	"io"
	"math"
	"os"
	"path/filepath"
	"testing"
)

// The table of the plan and of the section, for cubes of half width 1 to 4 and 10.
func TestCubes(t *testing.T) {
	for k, want := range map[int]float64{1: 1.4560, 2: 1.7518, 3: 1.7470, 4: 1.7477, 10: 1.7476} {
		if got := Lattices["salt"].Cube(k).Sum; math.Abs(got-want) > 0.00005 {
			t.Errorf("half width %d: %.6f, want %.4f", k, got, want)
		}
	}
}

// The smallest cube by hand: 6/2 - 12/(4 sqrt 2) + 8/(8 sqrt 3).
func TestSmallest(t *testing.T) {
	want := 3 - 3/math.Sqrt2 + 1/math.Sqrt(3)
	if got := Lattices["salt"].Cube(1).Sum; math.Abs(got-want) > 1e-14 {
		t.Errorf("%.15f, want %.15f", got, want)
	}
}

// Each cube is neutral and has the ions that belong to its volume.
func TestNeutral(t *testing.T) {
	for name, l := range Lattices {
		perIon := 1.0 // the volume of one ion, in cubes of one step
		if name == "caesium" {
			perIon = 4
		}
		for k := 1; k <= 9; k++ {
			p := l.Cube(k)
			if math.Abs(p.Charge) > 1e-9 || math.Abs(p.Ions-math.Pow(float64(2*k), 3)/perIon) > 1e-9 {
				t.Errorf("%s, half width %d: charge %g and %g ions", name, k, p.Charge, p.Ions)
			}
		}
	}
}

// ewald computes the sum for the endless crystal by another road: the method of Ewald, which splits 1/r into a part that
// dies out quickly and a smooth part that is a sum over waves. The result does not depend on the split a.
func ewald(l Lattice, a float64) float64 {
	const n = 8     // steps to each side in the first sum, waves in the second
	const edge = 2. // the edge of the cell that repeats, in steps
	near := 0.0
	for x := -n; x <= n; x++ {
		for y := -n; y <= n; y++ {
			for z := -n; z <= n; z++ {
				if r := math.Sqrt(float64(x*x + y*y + z*z)); r > 0 {
					near += float64(l.Sign(x, y, z)) * math.Erfc(a*r) / r
				}
			}
		}
	}
	waves := 0.0
	for x := -n; x <= n; x++ {
		for y := -n; y <= n; y++ {
			for z := -n; z <= n; z++ {
				if x == 0 && y == 0 && z == 0 {
					continue
				}
				s := 0.0
				for i := range 8 {
					u, v, w := i&1, i>>1&1, i>>2&1
					s += float64(l.Sign(u, v, w)) * math.Cos(math.Pi*float64(x*u+y*v+z*w))
				}
				g2 := math.Pow(2*math.Pi/edge, 2) * float64(x*x+y*y+z*z)
				waves += s * 4 * math.Pi / (edge * edge * edge) / g2 * math.Exp(-g2/(4*a*a))
			}
		}
	}
	return l.Near * (near + waves + 2*a/math.Sqrt(math.Pi))
}

// The cubes of rock salt go to the sum of the endless crystal, and the sum has two more roads: Ewald, and the fast series
// 12 pi sum 1/cosh^2(pi/2 sqrt(m^2 + n^2)) over the odd m and n.
func TestEndlessSalt(t *testing.T) {
	series := 0.0
	for m := 1; m < 30; m += 2 {
		for n := 1; n < 30; n += 2 {
			series += 12 * math.Pi / math.Pow(math.Cosh(math.Pi/2*math.Hypot(float64(m), float64(n))), 2)
		}
	}
	l := Lattices["salt"]
	for _, a := range []float64{0.8, 1, 1.2} {
		if got := ewald(l, a); math.Abs(got-series) > 1e-9 {
			t.Errorf("Ewald with a = %g: %.12f, the series gives %.12f", a, got, series)
		}
	}
	for k := 4; k <= 40; k *= 2 {
		if e := math.Abs(l.Cube(k).Sum - series); e > 0.012/float64(k*k*k) {
			t.Errorf("half width %d: the error is %.2g", k, e)
		}
	}
}

// Caesium chloride: a cube ends with a wall of one kind of ion. The cubes then go to two values in turn, and the mean of
// the two is the sum of the endless crystal. Each one is off by (pi/2) (sqrt 3)/2, which follows from the charge in the
// walls.
func TestEndlessCaesium(t *testing.T) {
	l := Lattices["caesium"]
	want := ewald(l, 1)
	if other := ewald(l, 1.2); math.Abs(want-other) > 1e-9 {
		t.Fatalf("Ewald gives %.12f and %.12f", want, other)
	}
	a, b := l.Cube(39).Sum, l.Cube(40).Sum
	if math.Abs((a+b)/2-want) > 1e-4 {
		t.Errorf("the mean of two cubes is %.6f, want %.6f", (a+b)/2, want)
	}
	if off := math.Pi * math.Sqrt(3) / 4; math.Abs((b-a)/2-off) > 0.002 {
		t.Errorf("half the jump is %.5f, want %.5f", (b-a)/2, off)
	}
}

// The balls: 6, then 6 - 12/sqrt 2, then + 8/sqrt 3, as in the section, and the jumps do not become smaller.
func TestBalls(t *testing.T) {
	b := Lattices["salt"].Balls(30)
	for i, want := range []float64{6, 6 - 12/math.Sqrt2, 6 - 12/math.Sqrt2 + 8/math.Sqrt(3)} {
		if math.Abs(b[i].Sum-want) > 1e-12 {
			t.Errorf("ball %d: %.6f, want %.6f", i+1, b[i].Sum, want)
		}
	}
	jump := func(from, to float64) (most float64) {
		for i := 1; i < len(b); i++ {
			if b[i].R > from && b[i].R <= to {
				most = max(most, math.Abs(b[i].Sum-b[i-1].Sum))
			}
		}
		return
	}
	if small, large := jump(1, 8), jump(20, 30); large < small {
		t.Errorf("the largest jump is %.1f up to 8 distances and %.1f from 20 to 30", small, large)
	}
}

// The energy of the example in the section: 861 kJ/mol at 282.0 pm, and four times as much for two charges on each ion.
func TestEnergy(t *testing.T) {
	one, _ := Energy(1.7476, 1, 282.0)
	two, _ := Energy(1.7476, 2, 282.0)
	if math.Abs(one-861) > 0.5 || math.Abs(two/one-4) > 1e-12 {
		t.Errorf("%.2f and %.2f kJ/mol", one, two)
	}
}

// The commands of README.md give the files of out/ again.
func TestOutput(t *testing.T) {
	for _, name := range []string{"salt", "caesium"} {
		dir := t.TempDir()
		args := []string{"-out", dir}
		if name == "caesium" {
			args = append(args, "-lattice", name)
		}
		if err := run(args, io.Discard); err != nil {
			t.Fatal(err)
		}
		for _, file := range []string{"cubes.csv", "balls.csv", "summary.json"} {
			got, err := os.ReadFile(filepath.Join(dir, file))
			if err != nil {
				t.Fatal(err)
			}
			want, err := os.ReadFile(filepath.Join("out", name, file))
			if err != nil {
				t.Fatal(err)
			}
			if !bytes.Equal(got, want) {
				t.Errorf("%s differs from out/%s/%s: run the commands of README.md again", file, name, file)
			}
		}
	}
}

func TestFlags(t *testing.T) {
	dir := t.TempDir()
	for _, args := range [][]string{{}, {"-out", dir, "-lattice", "sugar"}, {"-out", dir, "-cubes", "1"}, {"-out", dir, "-balls", "NaN"}, {"-out", dir, "-charge", "0"}, {"-out", dir, "-distance", "-3"}, {"-x"}} {
		if err := run(args, io.Discard); err == nil {
			t.Errorf("%v: no error", args)
		}
	}
}
