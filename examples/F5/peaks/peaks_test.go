package peaks

import (
	"math"
	"testing"
)

// near fails the test when two numbers differ by more than the room between them.
func near(t *testing.T, name string, got, want, room float64) {
	t.Helper()
	if !(math.Abs(got-want) <= room) {
		t.Errorf("%s: got %v, expected %v", name, got, want)
	}
}

// The seven readings of Section 6.1. The six strips were added with a pencil.
func TestAreaOfSevenReadings(t *testing.T) {
	x := []float64{0, 2, 4, 6, 8, 10, 12}
	y := []float64{1, 14, 61, 100, 61, 14, 1}
	cases := []struct {
		name     string
		from, to float64
		floor    Floor
		want     float64
	}{
		{"all six strips", 0, 12, Level(0), 502},
		{"the first strip", 0, 2, Level(0), 15},
		{"the two in the middle", 4, 8, Level(0), 322},
		{"a level floor at 1", 0, 12, Level(1), 490},
		{"a floor that climbs from 0 to 2", 0, 12, Line(0, 0, 12, 2), 490},
		{"a floor above the signal", 0, 2, Level(10), -5},
	}
	for _, c := range cases {
		got, err := Area(x, y, c.from, c.to, c.floor)
		if err != nil {
			t.Errorf("%s: %v", c.name, err)
		}
		near(t, c.name, got, c.want, 1e-9)
	}
}

// The share inside the limits is a value of the error function, and the piece
// under a straight floor is a rectangle.
func TestLimitsOfABell(t *testing.T) {
	x := Times(-6, 6, 0.01)
	bell := Bell(1, 0, 1)
	y := Sum(x, bell)
	for _, a := range []float64{1, 1.5, 2, 2.5, 3, 4} {
		inside := math.Sqrt(2*math.Pi) * math.Erf(a/math.Sqrt2)
		got, err := Area(x, y, -a, a, Level(0))
		if err != nil {
			t.Fatal(err)
		}
		near(t, "inside", got, inside, 1e-4)
		got, err = Area(x, y, -a, a, Line(-a, bell(-a), a, bell(a)))
		if err != nil {
			t.Fatal(err)
		}
		near(t, "foot to foot", got, inside-2*a*math.Exp(-a*a/2), 1e-4)
	}
}

func TestBadInput(t *testing.T) {
	x := []float64{0, 1, 2}
	y := []float64{0, 5, 0}
	none := func(x float64) float64 { return math.NaN() }
	cases := []struct {
		x, y     []float64
		from, to float64
		floor    Floor
		want     string
	}{
		{x, []float64{1, 2}, 0, 2, Level(0), "found 3 times and 2 signals, and each time needs one signal"},
		{x[:1], y[:1], 0, 2, Level(0), "found 1 readings, and one strip needs 2"},
		{x, []float64{0, math.NaN(), 0}, 0, 2, Level(0),
			"reading 2: found time 1 and signal NaN, and numbers were expected"},
		{[]float64{0, 2, 1}, y, 0, 2, Level(0), "reading 3: found time 1 after 2, and the times must grow"},
		{x, y, 2, 1, Level(0), "found the limits 2 and 1, and the first must be the smaller one"},
		{x, y, 0, 3, Level(0), "found the limits 0 and 3, and the record goes from 0 to 2"},
		{x, y, 0, 2, none, "reading 1: the floor has no height at the time 0"},
	}
	for _, c := range cases {
		_, err := Area(c.x, c.y, c.from, c.to, c.floor)
		if err == nil {
			t.Errorf("no error, expected %q", c.want)
		} else if err.Error() != c.want {
			t.Errorf("got %q, expected %q", err, c.want)
		}
	}
}

// A sloping floor under the signal and under the strips changes nothing, and
// minutes in place of seconds divide the area by 60.
func TestWhatMustStay(t *testing.T) {
	x := Times(0, 30, 0.5)
	bell, slope := Bell(40, 15, 3), Line(0, 4, 30, 10)
	flat, err := Area(x, Sum(x, bell), 0, 30, Level(0))
	if err != nil {
		t.Fatal(err)
	}
	sloping, err := Area(x, Sum(x, bell, slope), 0, 30, slope)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "on a slope", sloping, flat, 1e-9)
	minutes := []float64{}
	for _, s := range x {
		minutes = append(minutes, s/60)
	}
	small, err := Area(minutes, Sum(x, bell), 0, 0.5, Level(0))
	if err != nil {
		t.Fatal(err)
	}
	near(t, "in minutes", small, flat/60, 1e-9)
}

// For two equal bells the valley is in the middle. For a small one behind it, the
// slope of the sum is zero at the valley.
func TestValley(t *testing.T) {
	x := Times(-6, 10, 0.001)
	got, err := Valley(x, Sum(x, Bell(1, 0, 1), Bell(1, 4, 1)), 0, 4)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "equal bells", got, 2, 0.0011)
	big, small := Bell(1, 0, 1), Bell(0.2, 4, 1)
	got, err = Valley(x, Sum(x, big, small), 0, 4)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "slope at the valley", got*big(got)+(got-4)*small(got), 0, 1e-3)
	_, err = Valley(x, Sum(x, big, Bell(0.2, 3, 1)), 0, 3)
	want := "no valley between 0 and 3: the lowest reading is not inside"
	if err == nil || err.Error() != want {
		t.Errorf("got %v, expected %q", err, want)
	}
}

func TestTwoHeights(t *testing.T) {
	x := Times(-6, 8, 0.5)
	a, b := Sum(x, Bell(1, 0, 1)), Sum(x, Bell(1, 2, 1))
	h1, h2, err := TwoHeights(Sum(x, Bell(100, 0, 1), Bell(20, 2, 1)), a, b)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "first height", h1, 100, 1e-9)
	near(t, "second height", h2, 20, 1e-9)
	if _, _, err := TwoHeights(a, a, a); err == nil {
		t.Error("two shapes that are the same gave no error")
	}
}

// The peak with a tail has the area that was put in, its top lies on the bell
// without the tail, and its mean time is late by the time of the tail.
func TestTailed(t *testing.T) {
	x := Times(-10, 80, 0.002)
	bell := Bell(100/math.Sqrt(2*math.Pi), 0, 1)
	for _, tail := range []float64{0.5, 1, 2, 3} {
		y := Sum(x, Tailed(100, 0, 1, tail))
		area, err := Area(x, y, -10, 80, Level(0))
		if err != nil {
			t.Fatal(err)
		}
		near(t, "area", area, 100, 1e-6)
		top, height, err := Top(x, y, -10, 80, Level(0))
		if err != nil {
			t.Fatal(err)
		}
		near(t, "top on the bell", height, bell(top), 0.05)
		late := []float64{}
		for i := range x {
			late = append(late, x[i]*y[i])
		}
		mean, err := Area(x, late, -10, 80, Level(0))
		if err != nil {
			t.Fatal(err)
		}
		near(t, "mean time", mean/area, tail, 1e-6)
	}
}

// Both halves of a bell at the share s are sqrt(-2 ln s) wide.
func TestHalvesOfABell(t *testing.T) {
	x := Times(-6, 6, 0.01)
	y := Sum(x, Bell(7, 0, 1))
	for _, share := range []float64{0.5, 0.1} {
		front, back, err := Halves(x, y, -6, 6, share, Level(0))
		if err != nil {
			t.Fatal(err)
		}
		near(t, "front", front, math.Sqrt(-2*math.Log(share)), 1e-4)
		near(t, "back", back, math.Sqrt(-2*math.Log(share)), 1e-4)
	}
	_, _, err := Halves(x, y, -1, 1, 0.1, Level(0))
	want := "the signal does not fall to 0.1 of the height on both sides"
	if err == nil || err.Error() != want {
		t.Errorf("got %v, expected %q", err, want)
	}
}

// The weights are written out: half a step at the two ends, a whole one between.
func TestNoise(t *testing.T) {
	x := []float64{0, 1, 2, 4}
	near(t, "four readings", Noise(x, 0, 4, 2), 2*math.Sqrt(0.25+1+2.25+1), 1e-12)
}

// The worst error of the strips under a bell is 2 exp(-2 pi^2 / step^2).
func TestWorst(t *testing.T) {
	for _, step := range []float64{1.5, 2, 2.5} {
		got, err := Worst(step)
		if err != nil {
			t.Fatal(err)
		}
		near(t, "worst error", got, 2*math.Exp(-2*math.Pi*math.Pi/step/step), 2e-4)
	}
}
