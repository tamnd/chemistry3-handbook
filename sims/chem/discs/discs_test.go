package discs

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The discs of the tests.
const (
	radius = 0.2  // nm
	mass   = 45.0 // u
)

func box(t *testing.T, n int, phi, T float64, run uint64) *Box {
	t.Helper()
	b, err := New(n, radius*math.Sqrt(math.Pi*float64(n)/phi), radius, mass, T, 1921, run)
	if err != nil {
		t.Fatal(err)
	}
	return b
}

// two puts two discs in a box by hand.
func two(x, y, vx, vy [2]float64) *Box {
	b := &Box{N: 2, L: 10, Radius: radius, Mass: mass, T: 300, H: 10, nx: 3, ny: 3, wx: 10.0 / 3, wy: 10.0 / 3, in: make([][]int32, 9),
		x: x[:], y: y[:], vx: vx[:], vy: vy[:], at: make([]float64, 2), turn: make([]uint32, 2), cx: make([]int, 2), cy: make([]int, 2)}
	for i := range 2 {
		b.cx[i], b.cy[i] = int(b.x[i]/b.wx), int(b.y[i]/b.wx)
		c := b.cy[i]*3 + b.cx[i]
		b.in[c] = append(b.in[c], int32(i))
	}
	for i := range 2 {
		b.predict(i, 0, 0)
	}
	return b
}

// One collision by hand. Disc 1 rests and disc 0 comes along x with the speed v, a distance h off the centre. They touch
// when the centres are 2R apart, and the energy along the line of centres is m v^2/4 (1 - h^2/(2R)^2).
func TestOneCollision(t *testing.T) {
	const v = 0.5
	for _, c := range []struct{ h, from, to float64 }{
		{0, 1, 5}, {0.1, 1, 5}, {0.3, 1, 5}, {-0.39, 1, 5}, // through some cells
		{0, 8, 1}, {0.2, 8, 1}, // over the edge of the box
	} {
		b := two([2]float64{c.from, c.to}, [2]float64{4, 4 + c.h}, [2]float64{v, 0}, [2]float64{0, 0})
		h, ok := b.Next(1000)
		if !ok {
			t.Fatalf("h = %g: no collision", c.h)
		}
		way := math.Mod(c.to-c.from+10, 10) - math.Sqrt(4*radius*radius-c.h*c.h)
		if math.Abs(b.Now-way/v) > 1e-12 {
			t.Errorf("h = %g: they meet at %.15g ps, want %.15g", c.h, b.Now, way/v)
		}
		want := mass * v * v / 4 * (1 - c.h*c.h/(4*radius*radius))
		if math.Abs(h.Energy-want) > 1e-12 {
			t.Errorf("h = %g: the energy along the line of centres is %.15g, want %.15g", c.h, h.Energy, want)
		}
		if c.h == 0 && (math.Abs(b.vx[0]) > 1e-15 || math.Abs(b.vx[1]-v) > 1e-15) {
			t.Errorf("head on, equal discs exchange their velocities, but got %g and %g", b.vx[0], b.vx[1])
		}
	}
	// Farther off than 2R they do not meet.
	if _, ok := two([2]float64{1, 5}, [2]float64{4, 4.41}, [2]float64{v, 0}, [2]float64{0, 0}).Next(100); ok {
		t.Error("two discs met at a distance of more than 2R")
	}
}

// The grid and the queue find the same next collision as a search over all the pairs and all the images of the box.
func TestNextIsTheFirst(t *testing.T) {
	t.Parallel()
	for run, phi := range []float64{0.02, 0.1, 0.35} {
		b := box(t, 40, phi, 300, uint64(run))
		for hit := range 1500 {
			first := math.Inf(1)
			for i := range b.N {
				xi, yi := b.Place(i)
				for j := range i {
					xj, yj := b.Place(j)
					for sx := -3; sx <= 3; sx++ {
						for sy := -3; sy <= 3; sy++ {
							first = math.Min(first, b.contact(xj-xi+float64(sx)*b.L, yj-yi+float64(sy)*b.L, b.vx[j]-b.vx[i], b.vy[j]-b.vy[i]))
						}
					}
				}
			}
			now := b.Now
			if _, ok := b.Next(1e9); !ok {
				t.Fatal("no collision")
			}
			if math.Abs(b.Now-now-first) > 1e-9 {
				t.Fatalf("cover %g, collision %d: after %.12g ps, but the first contact is after %.12g ps", phi, hit, b.Now-now, first)
			}
		}
	}
}

// The energy and the momentum do not change, and no two discs overlap.
func TestConserved(t *testing.T) {
	t.Parallel()
	for run, phi := range []float64{0.05, 0.3} {
		b := box(t, 500, phi, 300, uint64(run))
		e := b.Energy()
		if want := 499 * R * 300; math.Abs(e/want-1) > 1e-12 {
			t.Errorf("the energy is %g kJ/mol at the start, want %g", e, want)
		}
		for range 10 {
			for range 10000 {
				b.Next(1e9)
			}
			if d := math.Abs(b.Energy()/e - 1); d > 1e-12 {
				t.Errorf("cover %g: the energy changed by the part %g", phi, d)
			}
			if x, y := b.Momentum(); math.Hypot(x, y) > 1e-9 {
				t.Errorf("cover %g: the momentum is %g, %g u nm/ps, want 0", phi, x, y)
			}
			if c := b.Closest(); c < 2*radius-1e-9 {
				t.Errorf("cover %g: two centres are %.12g nm apart, less than 2R", phi, c)
			}
		}
	}
}

// chiSpeeds collects the speeds of a crowd many times and compares them with the law tail(v), the part of the discs that
// are faster than v. It gives chi^2 less its mean, in standard deviations.
func chiSpeeds(b *Box, times int, tail func(v float64) float64) float64 {
	const bins = 40
	top := 4 * math.Sqrt(R*b.T/b.Mass)
	got, want := make([]int, bins), make([]float64, bins)
	for range times {
		for _, v := range b.Speeds() {
			got[min(bins-1, int(v/top*bins))]++
		}
		b.Warm(20)
	}
	for k := range want {
		p := tail(top*float64(k)/bins) - tail(top*float64(k+1)/bins)
		if k == bins-1 {
			p = tail(top * float64(k) / bins)
		}
		want[k] = p * float64(b.N*times)
	}
	chi2, groups := stat.ChiSquare(got, want)
	f := float64(groups - 1)
	return (chi2 - f) / math.Sqrt(2*f)
}

// All the discs start with nearly one speed, and the collisions give the law of Maxwell and Boltzmann, which in two
// dimensions is exp(-m v^2/2RT) for the part that is faster than v. A small crowd with a fixed energy has its own law.
func TestSpeeds(t *testing.T) {
	t.Parallel()
	maxwell := func(v float64) float64 { return math.Exp(-mass * v * v / (2 * R * 300)) }
	b := box(t, 2000, 0.05, 300, 1)
	if z := chiSpeeds(b, 1, maxwell); z < 100 {
		t.Errorf("before the collisions the speeds already meet the law: %.1f standard deviations", z)
	}
	b.Warm(20)
	if z := chiSpeeds(b, 15, maxwell); math.Abs(z) > 4 {
		t.Errorf("2000 discs: chi^2 is %.1f standard deviations from its mean", z)
	}
	small := box(t, 6, 0.05, 300, 2)
	small.Warm(20)
	law := func(v float64) float64 {
		return math.Pow(math.Max(0, 1-6*mass*v*v/(2*25*R*300)), 4)
	}
	if z := chiSpeeds(small, 5000, law); math.Abs(z) > 4 {
		t.Errorf("6 discs: chi^2 is %.1f standard deviations from its mean", z)
	}
	small = box(t, 6, 0.05, 300, 2)
	small.Warm(20)
	if z := chiSpeeds(small, 5000, maxwell); z < 10 {
		t.Errorf("6 discs meet the law of a large crowd: %.1f standard deviations", z)
	}
}

func walls(t *testing.T, n int, l, h, radius, T float64, run uint64) *Box {
	t.Helper()
	b, err := NewWalls(n, l, h, radius, mass, T, 1662, run)
	if err != nil {
		t.Fatal(err)
	}
	return b
}

// In a box with walls the grid and the queue find the same next hit as a search over all the pairs and the four walls, and
// a wall gets 2 m v.
func TestNextWithWalls(t *testing.T) {
	t.Parallel()
	for run, side := range [][2]float64{{20, 10}, {3, 15}, {5, 5}} {
		b := walls(t, 40, side[0], side[1], radius, 300, uint64(run))
		var hits [2]int
		for hit := range 3000 {
			first, with, push := math.Inf(1), 0, 0.0
			see := func(d float64, j int, p float64) {
				if d < first {
					first, with, push = d, j, p
				}
			}
			for i := range b.N {
				xi, yi := b.Place(i)
				vx, vy := b.Velocity(i)
				if vx > 0 {
					see((b.L-radius-xi)/vx, Right, 2*mass*vx)
				} else {
					see((radius-xi)/vx, Left, -2*mass*vx)
				}
				if vy > 0 {
					see((b.H-radius-yi)/vy, Top, 2*mass*vy)
				} else {
					see((radius-yi)/vy, Bottom, -2*mass*vy)
				}
				for j := range i {
					xj, yj := b.Place(j)
					see(b.contact(xj-xi, yj-yi, b.vx[j]-vx, b.vy[j]-vy), 0, 0)
				}
			}
			now := b.Now
			h, ok := b.Next(1e9)
			if !ok {
				t.Fatal("no hit")
			}
			if math.Abs(b.Now-now-first) > 1e-9 || min(h.J, 0) != with || math.Abs(h.Push-push) > 1e-9 {
				t.Fatalf("box %v, hit %d: %+v after %.12g ps, want %d with the push %g after %.12g ps", side, hit, h, b.Now-now, with, push, first)
			}
			if h.J < 0 {
				hits[1]++
			} else {
				hits[0]++
			}
		}
		if hits[0] < 100 || hits[1] < 100 {
			t.Errorf("box %v: %d hits of pairs and %d on the walls are too few for a test", side, hits[0], hits[1])
		}
	}
}

// Walls keep the energy and all the discs inside.
func TestWallsKeepTheEnergy(t *testing.T) {
	t.Parallel()
	b := walls(t, 300, 30, 12, radius, 300, 1)
	e := b.Energy()
	if want := 300 * R * 300; math.Abs(e/want-1) > 1e-12 {
		t.Errorf("the energy is %g kJ/mol at the start, want %g", e, want)
	}
	for range 100000 {
		b.Next(1e9)
	}
	if d := math.Abs(b.Energy()/e - 1); d > 1e-11 {
		t.Errorf("the energy changed by the part %g", d)
	}
	if c := b.Closest(); c < 2*radius-1e-9 {
		t.Errorf("two centres are %.12g nm apart, less than 2R", c)
	}
	for i := range b.N {
		if x, y := b.Place(i); x < radius-1e-9 || x > b.L-radius+1e-9 || y < radius-1e-9 || y > b.H-radius+1e-9 {
			t.Errorf("disc %d is at %g, %g, in the wall", i, x, y)
		}
	}
}

func TestArguments(t *testing.T) {
	inf := math.Inf(1)
	for _, c := range []struct {
		n             int
		l, h, r, m, T float64
	}{{1, 10, 10, 0.2, 45, 300}, {5, 0.5, 10, 0.2, 45, 300}, {5, 10, 0, 0.2, 45, 300}, {5, 10, 10, 0, 45, 300}, {5, 10, 10, 0.2, 0, 300},
		{5, 10, 10, 0.2, 45, 0}, {5, 10, inf, 0.2, 45, 300}, {5, 10, 10, 0.2, 45, math.NaN()}, {500, 10, 10, 0.2, 45, 300}} {
		if _, err := NewWalls(c.n, c.l, c.h, c.r, c.m, c.T, 1, 1); err == nil {
			t.Errorf("%+v: no error", c)
		}
	}
}
