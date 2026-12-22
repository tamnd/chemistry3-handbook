package model

import "math"

// Grid is a set of places r that grow by one factor from each to the next, so that a nucleus and the edge of an atom both
// get enough of them. All lengths are in units of the Bohr radius a0, and all energies in hartree, until the end.
type Grid struct {
	H float64   // the step of ln r
	R []float64 // the places
}

// NewGrid gives the grid of an atom with z protons: from 1e-6/z to 60, with step h in ln r.
func NewGrid(z int, h float64) *Grid {
	first := 1e-6 / float64(z)
	n := int(math.Ceil(math.Log(60/first)/h)) + 1
	g := &Grid{H: h, R: make([]float64, n)}
	for i := range g.R {
		g.R[i] = first * math.Exp(float64(i)*h)
	}
	return g
}

// sum gives the integral of f(r) dr over the whole grid. In ln r the functions are smooth and vanish at both ends, and
// then the plain sum is as good as any rule.
func (g *Grid) sum(f func(i int) float64) float64 {
	s := 0.0
	for i, r := range g.R {
		s += f(i) * r
	}
	return s * g.H
}

// upTo gives the integral of f(r) dr from 0 to each place, with the rule for six places, whose error goes as h^6.
func (g *Grid) upTo(f []float64) []float64 {
	n := len(f)
	at := func(i int) float64 {
		if i < 0 || i >= n {
			return 0
		}
		return f[i] * g.R[i]
	}
	out := make([]float64, n)
	for i := 1; i < n; i++ {
		out[i] = out[i-1] + g.H/1440*(11*(at(i-3)+at(i+2))-93*(at(i-2)+at(i+1))+802*(at(i-1)+at(i)))
	}
	return out
}

// orbital solves the radial equation of Schroedinger for one electron in the potential v with the numbers n and l. It
// gives the energy and u(r), where u^2 dr is the chance to find the electron between r and r + dr. With u = sqrt(r) y
// and x = ln r the equation is y” = [(l + 1/2)^2 + 2r^2(v - e)] y. The method is that of Numerov, from both ends to the
// place where a slow ball would turn back. The energy is good when the two halves meet without a corner there, and it
// must have n - l - 1 nodes.
func (g *Grid) orbital(v []float64, n, l int, guess float64) (float64, []float64) {
	N, h := len(g.R), g.H
	lo, hi := math.Inf(1), 0.0
	c := (float64(l) + 0.5) * (float64(l) + 0.5)
	for i, r := range g.R {
		lo = math.Min(lo, v[i]+c/(2*r*r))
	}
	e := guess
	if !(e > lo && e < hi) {
		e = lo / 2
	}
	y, w, k := make([]float64, N), make([]float64, N), make([]float64, N)
	for try := 0; try < 200; try++ {
		turn := -1
		for i, r := range g.R {
			k[i] = c + 2*r*r*(v[i]-e)
			w[i] = 1 - h*h/12*k[i]
			if k[i] < 0 {
				turn = i
			}
		}
		if turn < 2 || turn > N-10 {
			if turn < 2 {
				lo = e
			} else {
				hi = e
			}
			e = (lo + hi) / 2
			continue
		}
		// outward: near the nucleus u goes as r^(l+1), so y as r^(l+1/2)
		for i := range 2 {
			y[i] = math.Exp((float64(l) + 0.5) * float64(i) * h)
		}
		nodes := 0
		for i := 1; i < turn; i++ {
			y[i+1] = ((12-10*w[i])*y[i] - w[i-1]*y[i-1]) / w[i+1]
			if y[i+1]*y[i] < 0 {
				nodes++
			}
			if math.Abs(y[i+1]) > 1e200 {
				for j := range i + 2 {
					y[j] *= 1e-200
				}
			}
		}
		if want := n - l - 1; nodes != want {
			if nodes > want {
				hi = e
			} else {
				lo = e
			}
			e = (lo + hi) / 2
			continue
		}
		// inward, from where the cloud has fallen by e^-45
		end, fall := turn, 0.0
		for end < N-1 && fall < 45 {
			end++
			fall += h * math.Sqrt(math.Max(0, k[end]))
		}
		for i := end; i < N; i++ {
			y[i] = 0
		}
		out := y[turn]
		y[end-1] = 1e-20
		for i := end - 1; i > turn; i-- {
			y[i-1] = ((12-10*w[i])*y[i] - w[i+1]*y[i+1]) / w[i-1]
		}
		f := out / y[turn]
		for i := turn; i < end; i++ {
			y[i] *= f
		}
		// the corner at the turning place, and the energy that takes it away in the first order
		corner := w[turn+1]*y[turn+1] + w[turn-1]*y[turn-1] - (12-10*w[turn])*y[turn]
		norm := 0.0
		for i, r := range g.R {
			norm += y[i] * y[i] * r * r
		}
		step := -y[turn] * corner / h / (2 * h * norm)
		if step > 0 {
			lo = e
		} else {
			hi = e
		}
		next := e + step
		if !(next > lo && next < hi) {
			next = (lo + hi) / 2
		}
		done := math.Abs(next-e) <= 1e-12*(1+math.Abs(e))
		e = next
		if done {
			break
		}
	}
	norm := 0.0
	for i, r := range g.R {
		norm += y[i] * y[i] * r * r
	}
	s := 1 / math.Sqrt(norm*h)
	if y[1] < 0 {
		s = -s
	}
	u := make([]float64, N)
	for i, r := range g.R {
		u[i] = s * y[i] * math.Sqrt(r)
	}
	return e, u
}
