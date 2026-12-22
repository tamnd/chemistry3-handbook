package kin

import (
	"errors"
	"math"
)

// System is a set of differential equations dy/dt = f(t, y) with its matrix of derivatives J[i][j] = df_i/dy_j.
type System interface {
	Dim() int
	F(t float64, y, dy []float64)
	Jac(t float64, y []float64, J [][]float64)
}

// Options of Solve. The zero value of a field takes the value in brackets.
type Options struct {
	Rel   float64 // the relative error of a step (1e-8)
	Abs   float64 // the absolute error of a step, in the unit of y (1e-12)
	First float64 // the first step (from the size of dy/dt)
	Fixed float64 // a step that does not change, for tests of the order; it turns the control of the error off
	Max   int     // the most steps (1000000)
}

// Stats counts the work of Solve.
type Stats struct{ Steps, Rejected, Newton int }

// The solver is the method Radau IIA of three stages and order 5 (E. Hairer and G. Wanner, Solving Ordinary
// Differential Equations II, section IV.8). It is implicit and L-stable: a fast step that is already over does not limit
// the step of the solver. Its stages are the values of a cubic polynomial that starts at y and obeys the equations at
// the three times t + c h, so the program computes the matrix of the method from c and has no table of coefficients.
var (
	radauC = [3]float64{(4 - math.Sqrt(6)) / 10, (4 + math.Sqrt(6)) / 10, 1}
	radauA = collocation(radauC)
	// The error of a step is the distance to a method of order 3 on the same stages. gamma0 is the inverse of the real
	// eigenvalue of the inverse of radauA.
	radauG = 1 / realEigen()
	radauE = [3]float64{radauG * (-13 - 7*math.Sqrt(6)) / 3, radauG * (-13 + 7*math.Sqrt(6)) / 3, -radauG / 3}
)

// collocation gives a[i][j], the integral from 0 to c[i] of the polynomial that is 1 at c[j] and 0 at the other nodes.
func collocation(c [3]float64) (a [3][3]float64) {
	for j := range c {
		p, q := c[(j+1)%3], c[(j+2)%3]
		d := (c[j] - p) * (c[j] - q)
		for i, x := range c {
			a[i][j] = (x*x*x/3 - (p+q)*x*x/2 + p*q*x) / d
		}
	}
	return a
}

// realEigen is the real root of x^3 - 9 x^2 + 36 x - 60, the characteristic polynomial of the inverse of radauA.
func realEigen() float64 {
	x := 3.6
	for range 20 {
		x -= (((x-9)*x+36)*x - 60) / ((3*x-18)*x + 36)
	}
	return x
}

// Solve follows y from t0 = times[0] through the times, which must rise, and gives y at each of them. The first row is
// y0. A step ends on each time, so that no value of the output comes from the polynomial between the ends of a step.
func Solve(s System, y0, times []float64, o Options) ([][]float64, Stats, error) {
	if len(times) == 0 {
		return nil, Stats{}, errors.New("kin: no times")
	}
	for i := 1; i < len(times); i++ {
		if !(times[i] > times[i-1]) {
			return nil, Stats{}, errors.New("kin: the times do not rise")
		}
	}
	out := [][]float64{append([]float64(nil), y0...)}
	st, err := follow(s, y0, times, o, func(d *Dense) bool {
		if d.T1 == times[len(out)] {
			out = append(out, d.Y1)
		}
		return true
	})
	if err != nil {
		return nil, st, err
	}
	return out, st, nil
}

// Dense is one step of the solver, from T0 to T1, with the polynomial between the ends.
type Dense struct {
	T0, T1 float64
	Y0, Y1 []float64
	z      [3][]float64
}

// At gives y at the time t of the step.
func (d *Dense) At(t float64) []float64 {
	if t == d.T0 {
		return append([]float64(nil), d.Y0...)
	}
	if t >= d.T1 {
		return append([]float64(nil), d.Y1...)
	}
	x := (t - d.T0) / (d.T1 - d.T0)
	out := append([]float64(nil), d.Y0...)
	for j := range 3 {
		p, q := radauC[(j+1)%3], radauC[(j+2)%3]
		w := x * (x - p) * (x - q) / (radauC[j] * (radauC[j] - p) * (radauC[j] - q))
		for i := range out {
			out[i] += float64(w * d.z[j][i])
		}
	}
	return out
}

// Follow runs the solver from t0 to t1 and calls each at every step. When each gives false, the run stops.
func Follow(s System, y0 []float64, t0, t1 float64, o Options, each func(*Dense) bool) (Stats, error) {
	return follow(s, y0, []float64{t0, t1}, o, each)
}

// follow ends a step on each of the times.
func follow(s System, y0, times []float64, o Options, each func(*Dense) bool) (Stats, error) {
	var st Stats
	n := s.Dim()
	t0, t1 := times[0], times[len(times)-1]
	stop := 1
	if len(y0) != n {
		return st, errors.New("kin: the start does not have one value for each species")
	}
	if !(t1 >= t0) {
		return st, errors.New("kin: the end is before the start")
	}
	if t1 == t0 {
		return st, nil
	}
	if o.Rel == 0 {
		o.Rel = 1e-8
	}
	if o.Abs == 0 {
		o.Abs = 1e-12
	}
	if o.Max == 0 {
		o.Max = 1_000_000
	}
	y := append([]float64(nil), y0...)
	f0 := make([]float64, n)
	s.F(t0, y, f0)
	scale := func(i int, a, b float64) float64 { return o.Abs + o.Rel*math.Max(math.Abs(a), math.Abs(b)) }
	norm := func(v, a, b []float64) float64 {
		m := 0.0
		for i := range v {
			e := v[i] / scale(i, a[i], b[i])
			m += e * e
		}
		return math.Sqrt(m / float64(n))
	}
	h := o.First
	if h == 0 {
		h = 1e-3 * (t1 - t0)
		if d := norm(f0, y, y); d > 0 {
			h = math.Min(h, 1/d)
		}
	}
	if o.Fixed > 0 {
		h = o.Fixed
	}
	J := square(n)
	big := square(3 * n)
	small := square(n)
	pb, ps := make([]int, 3*n), make([]int, n)
	var z, g [3][]float64
	for i := range 3 {
		z[i], g[i] = make([]float64, n), make([]float64, n)
	}
	rhs, tmp, e, y1 := make([]float64, 3*n), make([]float64, n), make([]float64, n), make([]float64, n)
	rounds := 10
	if o.Fixed > 0 {
		rounds = 60
	}
	t := t0
	rejected := false
	for t < t1 {
		if st.Steps+st.Rejected >= o.Max {
			return st, errors.New("kin: too many steps")
		}
		// The step goes to the next stop, or half of the way when it would leave a very short rest.
		goal, last := times[stop], false
		want := h
		switch rest := goal - t; {
		case h >= rest*(1-1e-10):
			h, last = rest, true
		case h > 0.5*rest && o.Fixed == 0:
			h = 0.5 * rest
		}
		if t+h == t {
			return st, errors.New("kin: the step is too small")
		}
		s.Jac(t, y, J)
		for i := range 3 {
			for j := range 3 {
				for a := range n {
					for b := range n {
						v := -h * radauA[i][j] * J[a][b]
						if i == j && a == b {
							v++
						}
						big[i*n+a][j*n+b] = v
					}
				}
			}
		}
		if !factor(big, pb) {
			h /= 2
			st.Rejected++
			continue
		}
		// The stages: z[i] = h sum_j a[i][j] f(t + c_j h, y + z[j]), by the iteration of Newton with J at the start.
		for i := range 3 {
			clear(z[i])
		}
		good, before := false, math.Inf(1)
		for range rounds {
			st.Newton++
			for j := range 3 {
				for a := range n {
					tmp[a] = y[a] + z[j][a]
				}
				s.F(t+radauC[j]*h, tmp, g[j])
			}
			for i := range 3 {
				for a := range n {
					v := -z[i][a]
					for j := range 3 {
						v += h * radauA[i][j] * g[j][a]
					}
					rhs[i*n+a] = v
				}
			}
			solve(big, pb, rhs)
			d := 0.0
			for i := range 3 {
				d = math.Max(d, norm(rhs[i*n:(i+1)*n], y, y))
				for a := range n {
					z[i][a] += rhs[i*n+a]
				}
			}
			// Below the error of a step, a change that no longer falls is the rounding of the numbers.
			if d < 1e-3 || before < 1 && d > 0.5*before {
				good = true
				break
			}
			if math.IsNaN(d) || d > 2*before {
				break
			}
			before = d
		}
		if !good && o.Fixed == 0 {
			h /= 4
			st.Rejected++
			rejected = true
			continue
		}
		if !good {
			return st, errors.New("kin: the stages of a fixed step do not converge")
		}
		for a := range n {
			y1[a] = y[a] + z[2][a]
		}
		grow := 1.0
		if o.Fixed == 0 {
			// The error, filtered by (1 - gamma0 h J)^-1 so that a fast mode that is over does not count.
			for a := range n {
				for b := range n {
					small[a][b] = -h * radauG * J[a][b]
				}
				small[a][a]++
				e[a] = radauG*h*f0[a] + radauE[0]*z[0][a] + radauE[1]*z[1][a] + radauE[2]*z[2][a]
			}
			if !factor(small, ps) {
				h /= 2
				st.Rejected++
				continue
			}
			solve(small, ps, e)
			size := norm(e, y, y1)
			grow = math.Min(8, math.Max(0.2, 0.9*math.Pow(math.Max(size, 1e-10), -0.25)))
			if size > 1 || math.IsNaN(size) {
				if math.IsNaN(size) {
					grow = 0.2
				}
				h *= math.Min(grow, 0.9)
				st.Rejected++
				rejected = true
				continue
			}
			if rejected {
				grow = math.Min(grow, 1)
			}
		}
		rejected = false
		st.Steps++
		d := &Dense{T0: t, T1: t + h, Y0: append([]float64(nil), y...), Y1: append([]float64(nil), y1...)}
		if last {
			d.T1 = goal
			stop++
		}
		for i := range 3 {
			d.z[i] = append([]float64(nil), z[i]...)
		}
		t = d.T1
		copy(y, y1)
		s.F(t, y, f0)
		if !each(d) {
			return st, nil
		}
		// A step that was cut to meet a stop says little about the size of the next one.
		h = math.Max(h*grow, math.Min(want, h*8))
		if o.Fixed > 0 {
			h = o.Fixed
		}
	}
	return st, nil
}

func square(n int) [][]float64 {
	m := make([][]float64, n)
	for i := range m {
		m[i] = make([]float64, n)
	}
	return m
}

// factor writes the LU factors of m over m, with row changes p. It gives false when m is singular.
func factor(m [][]float64, p []int) bool {
	n := len(m)
	for k := range n {
		q := k
		for i := k + 1; i < n; i++ {
			if math.Abs(m[i][k]) > math.Abs(m[q][k]) {
				q = i
			}
		}
		p[k] = q
		m[k], m[q] = m[q], m[k]
		if m[k][k] == 0 || math.IsNaN(m[k][k]) {
			return false
		}
		for i := k + 1; i < n; i++ {
			l := m[i][k] / m[k][k]
			m[i][k] = l
			if l == 0 {
				continue
			}
			for j := k + 1; j < n; j++ {
				m[i][j] -= l * m[k][j]
			}
		}
	}
	return true
}

// solve writes the solution of the system of factor over b. The rows of the factors moved whole, so b moves first.
func solve(m [][]float64, p []int, b []float64) {
	n := len(m)
	for k := range n {
		b[k], b[p[k]] = b[p[k]], b[k]
	}
	for i := range n {
		for j := range i {
			b[i] -= m[i][j] * b[j]
		}
	}
	for i := n - 1; i >= 0; i-- {
		for j := i + 1; j < n; j++ {
			b[i] -= m[i][j] * b[j]
		}
		b[i] /= m[i][i]
	}
}
