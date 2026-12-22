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

const radius = 128438 // fm, half of the side of the cube of one atom of gold

func within(t *testing.T, what string, got, want, part float64) {
	t.Helper()
	if !(math.Abs(got-want) <= part*math.Abs(want)) {
		t.Errorf("%s = %.6g, want %.6g within %.2g of it", what, got, want, part)
	}
}

// Rutherford gives the angle for seven values of p/b in his paper of 1911 (page 673).
func TestTableOfRutherford(t *testing.T) {
	b := nearest(79, 7.69)
	for _, row := range [][2]float64{{10, 5.7}, {5, 11.4}, {2, 28}, {1, 53}, {0.5, 90}, {0.25, 127}, {0.125, 152}} {
		got := atom{79, 0, radius}.turn(row[0]*b, 7.69, step)
		if math.Abs(got-row[1]) > 0.5 {
			t.Errorf("p/b = %g turns by %.2f degrees, want %g", row[0], got, row[1])
		}
		within(t, "the turn", got, 2*math.Atan(1/(2*row[0]))*180/math.Pi, 0.005)
	}
}

// The energy stays the same along a path, and a head-on particle turns back where the hill is as high as its energy.
func TestEnergy(t *testing.T) {
	for _, a := range []atom{{79, 0, radius}, {79, 60, radius}, {79, radius, radius}} {
		for _, p := range []float64{0.5, 10, 50, 3000} {
			least := math.Inf(1)
			a.path(p, 7.69, step, func(q state) {
				r := math.Hypot(q.x, q.y)
				least = min(least, r)
				within(t, "the energy", 7.69*(q.vx*q.vx+q.vy*q.vy)+a.hill(r), 7.69, 1e-3)
			})
			if a.R == 0 && p == 0.5 {
				within(t, "the nearest distance", least, 29.59, 0.02)
			}
		}
	}
}

// The counts of the point follow the formula in each ring, within 2 percent and 1.5 particles.
func TestPoint(t *testing.T) {
	const n = 50000
	a := atom{79, 0, radius}
	reach := miss(79, 7.69, 10)
	count := map[int]int{}
	for _, x := range near(a, 7.69, reach, n, stat.Rand(1, 1)) {
		count[int(x/10)]++
	}
	for i := 1; i < 16; i++ {
		p, q := miss(79, 7.69, float64(10*i)), miss(79, 7.69, float64(10*i+10))
		if i == 1 {
			continue // the electrons and the end of the atom touch the edge of the first ring
		}
		if want := n * (p*p - q*q) / (reach * reach); math.Abs(float64(count[i])-want) > 1.5+0.02*want {
			t.Errorf("%d particles turn by %d to %d degrees, want %.1f", count[i], 10*i, 10*i+10, want)
		}
	}
	within(t, "rutherford against its mean", mean(79, 7.69, 1, 89.9, 90.1), rutherford(79, 7.69, 1, 90), 1e-4)
}

// A fast particle crosses a fat ball almost on a straight line. The push along that line gives the turn
// b p sqrt(R^2 - p^2)/R^3, which is b/(2 R) at the most.
func TestBall(t *testing.T) {
	a, b := atom{79, radius, radius}, nearest(79, 7.69)
	for _, x := range []float64{0.1, 0.3, 0.6, 0.9} {
		within(t, "the turn of a ball", a.turn(x*radius, 7.69, step), b/radius*x*math.Sqrt(1-x*x)*180/math.Pi, 0.01)
	}
	within(t, "the largest turn", a.largest(7.69, step), b/2/radius*180/math.Pi, 0.01)
	// The turns add as steps at random: the mean of the square is hits (b/R)^2/6.
	const m = 2.36e-8
	sum := 0.0
	turns := foil(a, 7.69, m, 4000, stat.Rand(1, 2))
	for _, x := range turns {
		sum += x * x
	}
	hits := m * math.Pi * radius * radius
	within(t, "the mean square", sum/float64(len(turns)), hits/6*math.Pow(b/radius*180/math.Pi, 2), 0.06)
}

// A ball sends a head-on particle back when its hill is higher than the energy: 1.5 b is the largest radius.
func TestLargestBall(t *testing.T) {
	r := 1.5 * nearest(79, 7.69)
	if x := (atom{79, 0.98 * r, radius}).turn(1e-3, 7.69, 0.01); x < 170 {
		t.Errorf("a ball a little smaller turns a head-on particle by %.1f degrees", x)
	}
	if x := (atom{79, 1.02 * r, radius}).turn(1e-3, 7.69, 0.01); x > 10 {
		t.Errorf("a ball a little larger turns a head-on particle by %.1f degrees", x)
	}
}

// The command gives the files of out/ again.
func TestOutput(t *testing.T) {
	dir := t.TempDir()
	if err := run([]string{"-out", dir}, io.Discard); err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"point.csv", "fat.csv", "largest.csv", "paths.csv", "summary.json"} {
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

func TestBadFlags(t *testing.T) {
	for _, args := range [][]string{{}, {"-out", "x", "-energy", "0"}, {"-out", "x", "-ball", "2"}, {"-out", "x", "-paths", "3"}} {
		if run(args, io.Discard) == nil {
			t.Errorf("no error for %v", args)
		}
	}
}
