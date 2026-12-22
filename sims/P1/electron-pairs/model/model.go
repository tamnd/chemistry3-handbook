// Package model puts points on a sphere that push each other away, and lets them move downhill until they rest. It has no
// fmt, so that a WebAssembly bundle can use it.
package model

import (
	"errors"
	"math"
	"math/rand/v2"
)

// Vec is a place on the sphere with radius 1.
type Vec [3]float64

func dot(a, b Vec) float64 { return float64(a[0]*b[0]) + float64(a[1]*b[1]) + float64(a[2]*b[2]) }

func unit(a Vec) Vec {
	r := math.Sqrt(dot(a, a))
	return Vec{a[0] / r, a[1] / r, a[2] / r}
}

// Angle is the angle between two places, seen from the middle of the sphere, in degrees.
func Angle(a, b Vec) float64 {
	c := Vec{a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]}
	return math.Atan2(math.Sqrt(dot(c, c)), dot(a, b)) * 180 / math.Pi
}

// Set is a set of points. Two points i and j have the energy Push[i] Push[j]/r, where r is the straight distance.
type Set struct {
	At     []Vec
	Push   []float64
	Energy float64

	slope []Vec   // the slope of the energy for each point, along the sphere
	step  float64 // how far a point goes for a slope of 1
	try   []Vec
}

// New puts one point for each push on the sphere, at random.
func New(push []float64, r *rand.Rand) (*Set, error) {
	if len(push) < 2 || len(push) > 100 {
		return nil, errors.New("want 2 to 100 points")
	}
	s := &Set{Push: append([]float64(nil), push...), step: 0.1}
	for _, p := range push {
		if !(p > 0) || p > 1000 {
			return nil, errors.New("want a push above 0 and up to 1000")
		}
		s.At = append(s.At, unit(Vec{r.NormFloat64(), r.NormFloat64(), r.NormFloat64()}))
	}
	s.slope, s.try = make([]Vec, len(push)), make([]Vec, len(push))
	s.Energy = s.energy(s.At)
	return s, nil
}

func (s *Set) energy(at []Vec) float64 {
	e := 0.0
	for i := range at {
		for j := range i {
			d := Vec{at[i][0] - at[j][0], at[i][1] - at[j][1], at[i][2] - at[j][2]}
			e += s.Push[i] * s.Push[j] / math.Sqrt(dot(d, d))
		}
	}
	return e
}

// Force gives the largest force along the sphere on any point. At rest it is zero.
func (s *Set) Force() float64 {
	most := 0.0
	for i, a := range s.At {
		var g Vec
		for j, b := range s.At {
			if i == j {
				continue
			}
			d := Vec{a[0] - b[0], a[1] - b[1], a[2] - b[2]}
			r2 := dot(d, d)
			w := s.Push[i] * s.Push[j] / (r2 * math.Sqrt(r2))
			for k := range g {
				g[k] -= float64(w * d[k])
			}
		}
		out := dot(g, a) // the part that points out of the sphere does no work
		for k := range g {
			g[k] -= float64(out * a[k])
		}
		s.slope[i] = g
		most = max(most, math.Sqrt(dot(g, g)))
	}
	return most
}

// Step moves all points at once a little way downhill. When the energy does not fall, it takes half the way, and after a
// good step it dares a longer one. It gives the largest force before the step.
func (s *Set) Step() float64 {
	f := s.Force()
	for range 60 {
		for i, a := range s.At {
			g := s.slope[i]
			s.try[i] = unit(Vec{a[0] - float64(s.step*g[0]), a[1] - float64(s.step*g[1]), a[2] - float64(s.step*g[2])})
		}
		if e := s.energy(s.try); e <= s.Energy {
			s.At, s.try, s.Energy = s.try, s.At, e
			s.step *= 1.3
			return f
		}
		s.step /= 2
	}
	return f
}

// Rest steps until no force is larger than small, or until most steps are done. It says whether the points rest.
func (s *Set) Rest(small float64, most int) bool {
	for range most {
		if s.Step() < small {
			return true
		}
	}
	return false
}

// Turn turns the whole sphere so that the first point is at the top and the second one in the plane of x and z.
func (s *Set) Turn() {
	z := s.At[0]
	x := s.At[1]
	c := dot(x, z)
	x = Vec{x[0] - c*z[0], x[1] - c*z[1], x[2] - c*z[2]}
	if math.Sqrt(dot(x, x)) < 1e-4 { // the second point is at the bottom: any plane will do, so take the third
		x = Vec{1, 0, 0}
		if len(s.At) > 2 {
			x = s.At[2]
		} else if math.Abs(z[0]) > 0.9 {
			x = Vec{0, 1, 0}
		}
		c = dot(x, z)
		x = Vec{x[0] - c*z[0], x[1] - c*z[1], x[2] - c*z[2]}
	}
	x = unit(x)
	y := Vec{z[1]*x[2] - z[2]*x[1], z[2]*x[0] - z[0]*x[2], z[0]*x[1] - z[1]*x[0]}
	for i, a := range s.At {
		s.At[i] = Vec{dot(a, x), dot(a, y), dot(a, z)}
	}
}
