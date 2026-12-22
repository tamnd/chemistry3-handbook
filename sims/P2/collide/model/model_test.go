package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func box(t *testing.T, n int, phi, T float64, run uint64) *Box {
	t.Helper()
	b, err := New(n, Radius*math.Sqrt(math.Pi*float64(n)/phi), Radius, Mass, T, 1921, run)
	if err != nil {
		t.Fatal(err)
	}
	return b
}

// two puts two discs in a box by hand.
func two(x, y, vx, vy [2]float64) *Box {
	b := &Box{N: 2, L: 10, Radius: Radius, Mass: Mass, T: 300, cells: 3, width: 10.0 / 3, in: make([][]int32, 9),
		x: x[:], y: y[:], vx: vx[:], vy: vy[:], at: make([]float64, 2), turn: make([]uint32, 2), cx: make([]int, 2), cy: make([]int, 2)}
	for i := range 2 {
		b.cx[i], b.cy[i] = int(b.x[i]/b.width), int(b.y[i]/b.width)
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
		way := math.Mod(c.to-c.from+10, 10) - math.Sqrt(4*Radius*Radius-c.h*c.h)
		if math.Abs(b.Now-way/v) > 1e-12 {
			t.Errorf("h = %g: they meet at %.15g ps, want %.15g", c.h, b.Now, way/v)
		}
		want := Mass * v * v / 4 * (1 - c.h*c.h/(4*Radius*Radius))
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
			if c := b.Closest(); c < 2*Radius-1e-9 {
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
	maxwell := func(v float64) float64 { return math.Exp(-Mass * v * v / (2 * R * 300)) }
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
		return math.Pow(math.Max(0, 1-6*Mass*v*v/(2*25*R*300)), 4)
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

// The number of collisions agrees with the theory: Z n^2/2 for each time and area.
func TestCollisionRate(t *testing.T) {
	t.Parallel()
	for run, c := range []struct{ phi, T, tol float64 }{
		{0.005, 300, 0.01}, {0.05, 300, 0.01}, {0.05, 600, 0.01}, {0.15, 300, 0.01}, {0.3, 300, 0.015},
	} {
		b := box(t, 2000, c.phi, c.T, uint64(run))
		b.Warm(20)
		const hits = 100000
		for range hits {
			b.Next(1e9)
		}
		n := float64(b.N)
		got := hits / b.Now * 2 * b.L * b.L / (n * (n - 1))
		want := MeetRate(Radius, Mass, c.T, c.phi)
		if math.Abs(got/want-1) > c.tol {
			t.Errorf("cover %g at %g K: Z = %.5g nm^2/ps, and the theory gives %.5g", c.phi, c.T, got, want)
		}
	}
}

// The part of the collisions with the energy ea or more along the line of centres is exp(-ea/RT) in a large crowd, and
// (1 - ea/E)^(n - 3/2) in a crowd of n with the energy E.
func TestShareOfHits(t *testing.T) {
	t.Parallel()
	const hits = 300000
	for run, n := range []int{5, 20, 50, 2000} {
		b := box(t, n, 0.05, 300, uint64(run))
		b.Warm(20)
		levels := []float64{2, 5, 10, 15}
		over := make([]int, len(levels))
		for range hits {
			h, _ := b.Next(1e9)
			for k, ea := range levels {
				if h.Energy >= ea {
					over[k]++
				}
			}
		}
		for k, ea := range levels {
			got, want := float64(over[k])/hits, ShareOf(n, ea, 300)
			if err := math.Sqrt(want * (1 - want) / hits); math.Abs(got-want) > 4*err {
				t.Errorf("%d discs, %g kJ/mol: the part %.5f, want %.5f +- %.5f", n, ea, got, want, err)
			}
		}
	}
	for _, ea := range []float64{2, 10, 15} {
		last := math.Inf(1)
		for _, n := range []int{10, 100, 1000, 10000} {
			d := math.Abs(ShareOf(n, ea, 300)/Share(ea, 300) - 1)
			if d >= last {
				t.Errorf("%g kJ/mol: %d discs are no closer to exp(-ea/RT) than fewer discs", ea, n)
			}
			last = d
		}
		if last > 0.003 {
			t.Errorf("%g kJ/mol: 10000 discs are off by the part %g", ea, last)
		}
	}
}

func mix(T float64) Mix {
	return Mix{A: 1000, B: 1000, Phi: 0.05, T: T, Barrier: Ea, Radius: Radius, Mass: Mass}
}

// With the numbers of A and B kept, the crowd shows the constant of collision theory, and ln k against 1/T is a line.
// Collision theory has k ~ sqrt(T) exp(-Ea/RT), so ln(k/sqrt(T)) has the slope -Ea/R, and ln k itself has a slope that is
// steeper by about RT/2 (2 kJ/mol at most here).
func TestArrhenius(t *testing.T) {
	t.Parallel()
	var x, y, plain, bar []float64
	for i, T := range []float64{250, 300, 350, 400, 500, 600} {
		c, err := mix(T).Steady(3000, 1921, uint64(i))
		if err != nil {
			t.Fatal(err)
		}
		k, e := c.K()
		want := MeetRate(Radius, Mass, T, 0.05) * ShareOf(2000, Ea, T)
		if math.Abs(k-want) > 4*e {
			t.Errorf("%g K: k = %.5g +- %.2g nm^2/ps, and the theory gives %.5g", T, k, e, want)
		}
		x, y, bar = append(x, 1/(R*T)), append(y, math.Log(k/math.Sqrt(T))), append(bar, e/k)
		plain = append(plain, math.Log(k))
	}
	l, err := stat.Fit(x, y, bar)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(-l.B-Ea) > 4*l.ErrB || l.ErrB > 0.03*Ea {
		t.Errorf("the slope gives Ea = %.2f +- %.2f kJ/mol, want %g", -l.B, l.ErrB, Ea)
	}
	if l.Chi2 > 4+4*math.Sqrt(8) {
		t.Errorf("the points do not lie on a line: chi^2 = %.1f for 4 degrees of freedom", l.Chi2)
	}
	p, _ := stat.Fit(x, plain, bar)
	if up := -p.B - Ea; up < R*250/2-4*p.ErrB || up > R*600/2+4*p.ErrB {
		t.Errorf("the plain slope is %.2f kJ/mol above Ea, want RT/2 of a temperature from 250 to 600 K", up)
	}
}

// The rate is of the first order in A and in B: at one temperature, twice the A gives twice the reactions, and the same
// holds for B. The total number of discs is the same in each crowd.
func TestOrders(t *testing.T) {
	t.Parallel()
	order := func(of func(n int) Mix) stat.Line {
		var x, y, bar []float64
		for i, n := range []int{250, 500, 1000} {
			c, err := of(n).Steady(3000, 7, uint64(i))
			if err != nil {
				t.Fatal(err)
			}
			rate := float64(c.Reactions) / c.Now
			x, y, bar = append(x, math.Log(float64(n))), append(y, math.Log(rate)), append(bar, 1/math.Sqrt(float64(c.Reactions)))
		}
		l, err := stat.Fit(x, y, bar)
		if err != nil {
			t.Fatal(err)
		}
		return l
	}
	m := mix(600)
	for name, l := range map[string]stat.Line{
		"A": order(func(n int) Mix { m := m; m.A, m.B, m.S = n, 500, 1500-n; return m }),
		"B": order(func(n int) Mix { m := m; m.A, m.B, m.S = 500, n, 1500-n; return m }),
	} {
		if math.Abs(l.B-1) > 4*l.ErrB || l.ErrB > 0.03 {
			t.Errorf("the order in %s is %.3f +- %.3f, want 1", name, l.B, l.ErrB)
		}
	}
}

// When A and B are used up, the crowd follows the law of the second order. Its constant is lower than the theory of a gas
// at equilibrium: the reaction takes the fast discs of A and B first, and the products keep their energy. Discs that do
// not react give A and B their speeds back, and the constant comes closer to the theory.
func TestDecay(t *testing.T) {
	t.Parallel()
	var part []float64
	for _, s := range []int{0, 6000} {
		m := mix(600)
		m.S = s
		half := m.HalfLife()
		var mid stat.Sample
		n, pairs, area := 0, 0.0, m.Side()*m.Side()
		const boxes = 4
		for run := range boxes {
			c, err := m.Crowd(1921, uint64(run))
			if err != nil {
				t.Fatal(err)
			}
			c.Run(half / 2)
			mid.Add(float64(c.Count[A]))
			c.Run(half)
			if c.Count[A]+c.Count[C] != m.A || c.Count[B]+c.Count[D] != m.B || c.Count[C] != c.Reactions || c.Count[D] != c.Reactions {
				t.Fatalf("the discs are not conserved: %v", c.Count)
			}
			n += c.Reactions
			pairs += c.Pairs
		}
		k := float64(n) * area / pairs
		// The constant of the whole run gives the number at the half of it.
		if want := Left(float64(m.A), float64(m.B), k/area, half/2); math.Abs(mid.Mean()-want) > 4*mid.Err()+0.01*float64(m.A) {
			t.Errorf("%d discs of S: %.1f of A at the time %.0f ps, and the law of the second order gives %.1f", s, mid.Mean(), half/2, want)
		}
		part = append(part, k/m.Theory())
	}
	t.Logf("k in parts of the theory: %.3f, and %.3f with 6000 discs that do not react", part[0], part[1])
	if part[0] < 0.8 || part[0] > 0.96 || part[1] < 0.9 || part[1] > 1.02 || part[1] <= part[0] {
		t.Errorf("k is %.3f of the theory, and %.3f with 6000 discs that do not react", part[0], part[1])
	}
}

// Left solves dA/dt = -k A B: the slope of the formula is the rate, and equal amounts are the limit of unequal ones.
func TestLeft(t *testing.T) {
	const k = 0.3
	for _, m := range [][2]float64{{1, 1}, {1, 2}, {2, 1}, {1, 1 + 1e-6}} {
		a, b := m[0], m[1]
		if got := Left(a, b, k, 0); math.Abs(got-a) > 1e-9 {
			t.Errorf("%v: %g at the start", m, got)
		}
		const h = 1e-4
		for _, x := range []float64{0.5, 3, 10} {
			l := Left(a, b, k, x)
			slope := (Left(a, b, k, x+h) - Left(a, b, k, x-h)) / (2 * h)
			if want := -k * l * (l + b - a); math.Abs(slope-want) > 1e-6 {
				t.Errorf("%v at %g: the slope is %g, want %g", m, x, slope, want)
			}
		}
	}
	m := mix(300)
	m.B = 1500
	if got := Left(1000, 1500, m.Theory()/(m.Side()*m.Side()), m.HalfLife()); math.Abs(got-500) > 1e-6 {
		t.Errorf("%g of 1000 are left after the half-life", got)
	}
}

func TestSamePath(t *testing.T) {
	path := func(seed uint64) (c *Crowd) {
		m := mix(400)
		m.A, m.B = 60, 60
		c, err := m.Crowd(seed, 3)
		if err != nil {
			t.Fatal(err)
		}
		c.Run(300)
		return c
	}
	a, b, other := path(5), path(5), path(6)
	for i := range a.N {
		if a.x[i] != b.x[i] || a.vy[i] != b.vy[i] {
			t.Fatal("the same seed gives another path")
		}
	}
	if a.x[0] == other.x[0] {
		t.Error("another seed gives the same path")
	}
}

func TestArguments(t *testing.T) {
	nan := math.NaN()
	for _, c := range []struct {
		a, b       int
		side, T, e float64
	}{{1, 0, 10, 300, 1}, {-1, 5, 10, 300, 1}, {5, 5, 0, 300, 1}, {5, 5, nan, 300, 1}, {5, 5, 10, 0, 1}, {5, 5, 10, 300, -1}, {5, 5, 10, 300, nan}, {5, 5, math.Inf(1), 300, 1}, {500, 500, 10, 300, 1}} {
		if _, err := NewCrowd(c.a, c.b, 0, c.side, Radius, Mass, c.T, c.e, 1, 1); err == nil {
			t.Errorf("%+v: no error", c)
		}
	}
	if _, err := (Mix{A: 5, B: 5, T: 300, Radius: Radius, Mass: Mass}).Crowd(1, 1); err == nil {
		t.Error("a crowd that covers nothing: no error")
	}
	if _, err := mix(300).Steady(0, 1, 1); err == nil {
		t.Error("no reactions to wait for: no error")
	}
}
