package model

import (
	"math"
	"testing"

	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func rest(t *testing.T, seed uint64, push ...float64) *Set {
	t.Helper()
	s, err := New(push, stat.Rand(seed, 1))
	if err != nil {
		t.Fatal(err)
	}
	if !s.Rest(1e-7, 20000) {
		t.Fatalf("%d points do not rest, force %.2g", len(push), s.Force())
	}
	return s
}

func ones(n int) []float64 {
	p := make([]float64, n)
	for i := range p {
		p[i] = 1
	}
	return p
}

func near(t *testing.T, what string, got, want, tolerance float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tolerance) {
		t.Errorf("%s: %.9g, want %.9g", what, got, want)
	}
}

// The energies of the regular shapes, from their distances: the line, the triangle, the tetrahedron, the double pyramid on
// a triangle and the octahedron. To four decimals these are the numbers of the plan.
func TestEnergies(t *testing.T) {
	for n, want := range map[int][2]float64{
		2: {1 / 2.0, 0.5},
		3: {3 / math.Sqrt(3), 1.7321},
		4: {6 / math.Sqrt(8.0/3), 3.6742},
		5: {1/2.0 + 6/math.Sqrt2 + 3/math.Sqrt(3), 6.4747},
		6: {3/2.0 + 12/math.Sqrt2, 9.9853},
	} {
		for seed := range uint64(20) {
			e := rest(t, seed, ones(n)...).Energy
			near(t, "energy", e, want[0], 1e-9)
			near(t, "energy of the plan", e, want[1], 0.00005)
		}
	}
}

// Twelve points go to the corners of an icosahedron, built here from the golden ratio.
func TestTwelve(t *testing.T) {
	g := (1 + math.Sqrt(5)) / 2
	var at []Vec
	for _, a := range []float64{-1, 1} {
		for _, b := range []float64{-g, g} {
			at = append(at, unit(Vec{0, a, b}), unit(Vec{a, b, 0}), unit(Vec{b, 0, a}))
		}
	}
	s := rest(t, 1, ones(12)...)
	near(t, "energy", s.Energy, s.energy(at), 1e-9)
}

func TestAngles(t *testing.T) {
	s := rest(t, 3, ones(4)...)
	for i := range s.At {
		for j := range i {
			near(t, "angle of the tetrahedron", Angle(s.At[i], s.At[j]), 109.471, 0.0005)
		}
	}
	count := map[int]int{}
	s = rest(t, 3, ones(5)...)
	for i := range s.At {
		for j := range i {
			a := math.Round(Angle(s.At[i], s.At[j]))
			count[int(a)]++
		}
	}
	if count[90] != 6 || count[120] != 3 || count[180] != 1 {
		t.Errorf("angles of five points: %v", count)
	}
}

// One strong point and three weak ones. By symmetry the weak ones sit on a circle, so one angle is left, and a search over
// that angle alone finds the lowest energy.
func TestStrongPoint(t *testing.T) {
	last := 109.4712
	for _, q := range []float64{1.2, 1.5, 2, 4} {
		energy := func(a float64) float64 { // a from the strong point to a weak one
			return 3*q/(2*math.Sin(a/2)) + 3/(math.Sqrt(3)*math.Sin(a))
		}
		lo, hi := math.Pi/2, math.Pi-0.01
		for range 200 {
			a, b := lo+(hi-lo)/3, hi-(hi-lo)/3
			if energy(a) < energy(b) {
				hi = b
			} else {
				lo = a
			}
		}
		s := rest(t, 5, q, 1, 1, 1)
		near(t, "energy", s.Energy, energy(lo), 1e-9)
		near(t, "angle to the strong point", Angle(s.At[0], s.At[1]), lo*180/math.Pi, 1e-4)
		between := Angle(s.At[1], s.At[2])
		near(t, "angle between weak points", between, 2*math.Asin(math.Sqrt(3)/2*math.Sin(lo))*180/math.Pi, 1e-4)
		if between >= last {
			t.Errorf("push %g: %.2f degrees between the weak points, not less than %.2f", q, between, last)
		}
		last = between
	}
}

// The energy never rises, and turning the sphere changes nothing.
func TestStepsAndTurn(t *testing.T) {
	s, _ := New(ones(9), stat.Rand(1, 1))
	for range 300 {
		e := s.Energy
		if s.Step(); s.Energy > e {
			t.Fatalf("the energy rises from %g to %g", e, s.Energy)
		}
	}
	for _, n := range []int{2, 3, 5, 9} {
		s := rest(t, 2, ones(n)...)
		e := s.Energy
		s.Turn()
		near(t, "energy after the turn", s.energy(s.At), e, 1e-12)
		near(t, "the first point", s.At[0][2], 1, 1e-15)
	}
}

func TestBad(t *testing.T) {
	for _, p := range [][]float64{nil, {1}, {1, 0}, {1, -1}, {1, math.NaN()}, ones(101)} {
		if _, err := New(p, stat.Rand(1, 1)); err == nil {
			t.Errorf("%v: no error", p)
		}
	}
}
