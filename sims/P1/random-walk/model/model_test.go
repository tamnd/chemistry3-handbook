package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func walk(t *testing.T, walkers, steps int, right float64, seed uint64) *Walk {
	t.Helper()
	w, err := NewWalk(walkers, right, stat.Rand(seed, 1))
	if err != nil {
		t.Fatal(err)
	}
	for range steps {
		w.Step()
	}
	return w
}

// The mean square distance is the number of steps. One crowd of 10,000 has a standard error of 1.4 percent, so ten crowds
// together are held to 2 percent, and each one to five standard errors.
func TestSquareRoot(t *testing.T) {
	for _, n := range []int{4, 16, 100, 400} {
		all := 0.0
		for seed := range uint64(10) {
			place, square := walk(t, 10000, n, 0.5, seed).Mean()
			all += square / 10
			if e := math.Sqrt(2.0 / 10000); math.Abs(square/float64(n)-1) > 5*e {
				t.Errorf("%d steps, seed %d: mean square %.2f", n, seed, square)
			}
			if math.Abs(place) > 5*math.Sqrt(float64(n)/10000) {
				t.Errorf("%d steps, seed %d: mean place %.3f", n, seed, place)
			}
		}
		if math.Abs(all/float64(n)-1) > 0.02 {
			t.Errorf("%d steps: mean square %.2f", n, all)
		}
	}
}

// With a drift the mean place grows with n and the mean square with its square.
func TestDrift(t *testing.T) {
	const n, right = 400, 0.55
	place, square := walk(t, 10000, n, right, 7).Mean()
	wantPlace, wantSquare := Law(n, right)
	if math.Abs(wantPlace-40) > 1e-9 || math.Abs(wantSquare-1996) > 1e-9 {
		t.Fatalf("the law gives %g and %g", wantPlace, wantSquare)
	}
	if math.Abs(place-wantPlace) > 5*math.Sqrt(396.0/10000) || math.Abs(square/wantSquare-1) > 0.02 {
		t.Errorf("mean place %.2f, mean square %.1f", place, square)
	}
}

// The law of the places: all chances add up to 1 and give the mean and the square of Law, and the crowd follows them.
func TestPlaces(t *testing.T) {
	for _, right := range []float64{0, 0.3, 0.5, 1} {
		p := Chances(100, right)
		var sum, place, square float64
		for i, x := range p {
			sum += x
			place += x * float64(i-100)
			square += x * float64((i-100)*(i-100))
		}
		a, b := Law(100, right)
		if math.Abs(sum-1) > 1e-11 || math.Abs(place-a) > 1e-9 || math.Abs(square-b) > 1e-7 {
			t.Errorf("right %g: %g, %g, %g; the law has %g and %g", right, sum, place, square, a, b)
		}
	}
	const walkers = 20000
	got, want := make([]int, 201), Chances(100, 0.5)
	for _, x := range walk(t, walkers, 100, 0.5, 3).Place {
		got[x+100]++
	}
	for i := range want {
		want[i] *= walkers
	}
	chi2, groups := stat.ChiSquare(got, want)
	if f := float64(groups - 1); chi2 > f+5*math.Sqrt(2*f) {
		t.Errorf("chi^2 = %.1f for %d groups", chi2, groups)
	}
}

// Perrin's grains: with a radius of 0.212 um, 206.7 kg/m^3 more than water and 20 °C, the example of the chapter turned
// round. The weight comes from the volume here, and the slope of the column from the energy of one step.
func TestHeight(t *testing.T) {
	g := Grain{0.212e-6, 206.7, 293.15}
	if h := g.Height() * math.Ln2 * 1e6; math.Abs(h-34.67) > 0.01 {
		t.Errorf("half height %.3f um", h)
	}
	g.Radius *= 2
	if h := g.Height() * math.Ln2 * 1e6; math.Abs(h-34.67/8) > 0.01 {
		t.Errorf("twice the radius: half height %.3f um", h)
	}
}

// The column thins as the law says, from the floor and from high up, and its half height is that of the formula.
func TestColumn(t *testing.T) {
	const walkers, step = 10000, 0.1
	for _, start := range []int{0, 40} {
		c, err := NewColumn(walkers, start, step, stat.Rand(1909, uint64(start)))
		if err != nil {
			t.Fatal(err)
		}
		for range 3000 {
			c.Step()
		}
		half, e := c.Half()
		if want := math.Ln2 / step; math.Abs(half-want) > 4*e || math.Abs(e/half-0.01) > 0.0005 {
			t.Errorf("start %d: half height %.3f, error %.3f, want %.3f levels", start, half, e, want)
		}
		got := c.Count()
		want := make([]float64, len(got)+1) // the last one is for all the levels above
		n := float64(walkers)
		for i := range got {
			want[i] = n * (1 - c.Up)
			n *= c.Up
		}
		want[len(got)] = n
		chi2, groups := stat.ChiSquare(append(got, 0), want)
		if f := float64(groups - 1); chi2 > f+5*math.Sqrt(2*f) {
			t.Errorf("start %d: chi^2 = %.1f for %d groups", start, chi2, groups)
		}
	}
}

func TestBad(t *testing.T) {
	r := stat.Rand(1, 1)
	for _, right := range []float64{-0.1, 1.1, math.NaN()} {
		if _, err := NewWalk(1, right, r); err == nil {
			t.Errorf("chance %g: no error", right)
		}
	}
	if _, err := NewWalk(0, 0.5, r); err == nil {
		t.Error("no walkers: no error")
	}
	if _, err := NewColumn(1, 0, math.NaN(), r); err == nil {
		t.Error("no step: no error")
	}
}
