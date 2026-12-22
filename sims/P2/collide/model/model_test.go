package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/discs"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func box(t *testing.T, n int, phi, T float64, run uint64) *discs.Box {
	t.Helper()
	b, err := discs.New(n, Radius*math.Sqrt(math.Pi*float64(n)/phi), Radius, Mass, T, 1921, run)
	if err != nil {
		t.Fatal(err)
	}
	return b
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
	at := func(c *Crowd, i int) [4]float64 {
		x, y := c.Place(i)
		vx, vy := c.Velocity(i)
		return [4]float64{x, y, vx, vy}
	}
	for i := range a.N {
		if at(a, i) != at(b, i) {
			t.Fatal("the same seed gives another path")
		}
	}
	if at(a, 0) == at(other, 0) {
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
