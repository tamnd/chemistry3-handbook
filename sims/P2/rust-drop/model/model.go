// Package model follows a drop of salt water on iron: oxygen diffuses to the metal, one place takes electrons, another gives them,
// and rust falls where hydroxide ions meet iron ions.
package model

import (
	"fmt"
	"math"
)

const (
	F   = 96485.33212 // C/mol
	RT  = 8.314462618 * 298.15
	dOH = 5.27e-9  // diffusion constants in m2/s at 25 °C, from the database phreeqc.dat of the U.S. Geological Survey
	dFe = 0.719e-9 //
	dNa = 1.33e-9
	dCl = 2.033e-9

	// The slopes of the two halves, in volts for a factor of 10, and the current that the iron gives at its standard potential, A/m2.
	// README.md says where they come from.
	slopeIron   = 0.04
	slopeOxygen = 0.12
	iron        = 0.01

	basic = 0.1 // mol/m3: with this much OH- the film covers half of what it can cover (pH 10)
)

// Shape says how the water lies on the iron.
type Shape int

const (
	Cap  Shape = iota // a drop: a part of a ball, open to the air at its whole surface
	Gap               // a flat layer below a tight cover such as a washer: air only at the edge
	Film              // a flat layer, open to the air above
)

// Drop is the water on the iron. All units are SI, with mol/m3 for concentrations.
type Drop struct {
	Shape  Shape
	Long   bool    // a long drop with this section in place of a round one; then all totals are for one metre
	Radius float64 // m
	Height float64 // m, in the middle
	Oxygen float64 // mol/m3, in water that is at rest with the air
	D      float64 // m2/s, of oxygen
	Rate   float64 // m/s: the rate at the metal, at the standard potential of the iron
	Salt   float64 // mol/m3 of NaCl; it only carries the current
	Film   float64 // the part of the giving that is left where the water is basic; 1 is no film
	Rings  int     // the grid: steps from the middle to the rim
	Layers int     // and from the metal to the surface
}

// State is the drop at one time. The slices go from the middle to the rim.
type State struct {
	Time   float64
	R      []float64 // m
	H      []float64 // m, the height of the water
	Area   []float64 // m2 of metal that belongs to each place
	Oxygen []float64 // the part of the full oxygen: place i, layer j is at i*(Layers+1)+j, and j = 0 is the metal
	Volt   []float64 // V, the metal against the water, from the standard potential of the iron
	Take   []float64 // A/m2, the current of the oxygen
	Give   []float64 // A/m2, the current of the iron
	Excess []float64 // mol/m3: [OH-] - 2 [Fe++]; the two are never in the same place, since they fall out together
	Rust   []float64 // mol of iron for each m2, fallen as Fe(OH)2
	Gone   []float64 // mol of iron for each m2 that has left the metal

	d      Drop
	volume []float64 // m3 of water for each place
	link   []float64 // m: water section divided by distance, between i and i+1
	stiff  [][]float64
	mass   []float64
	fixed  []bool
}

// Start puts the drop on the iron: full of oxygen everywhere, with no OH- and no iron in it.
func (d Drop) Start() (*State, error) {
	pos := func(xs ...float64) bool {
		for _, x := range xs {
			if !(x > 0) || math.IsInf(x, 0) {
				return false
			}
		}
		return true
	}
	if !pos(d.Radius, d.Height, d.Oxygen, d.D, d.Rate, d.Salt) || !(d.Film >= 0 && d.Film <= 1) {
		return nil, fmt.Errorf("want sizes, oxygen, D, rate and salt above 0, and a film from 0 to 1")
	}
	if d.Shape == Cap && d.Height > d.Radius {
		return nil, fmt.Errorf("the drop is higher than half a ball")
	}
	if d.Rings < 2 || d.Layers < 1 || d.Rings > 2000 || d.Layers > 200 {
		return nil, fmt.Errorf("want 2 to 2000 rings and 1 to 200 layers")
	}
	n := d.Rings + 1
	s := &State{d: d}
	for _, p := range []*[]float64{&s.R, &s.H, &s.Area, &s.Volt, &s.Take, &s.Give, &s.Excess, &s.Rust, &s.Gone, &s.volume} {
		*p = make([]float64, n)
	}
	s.link = make([]float64, d.Rings)
	for i := range s.R {
		// The steps get smaller towards the rim, where the water is thin.
		x := 1 - float64(i)/float64(d.Rings)
		s.R[i] = d.Radius * (1 - x*x)
		s.H[i] = d.height(s.R[i])
	}
	for i := range s.link {
		a, b := s.R[i], s.R[i+1]
		w := b - a
		mid := (a + b) / 2
		if d.Long {
			s.Area[i] += w // both halves of the drop
			s.Area[i+1] += w
			s.link[i] = 2 * d.height(mid) / w
		} else {
			s.Area[i] += math.Pi * w * (3*a + b) / 4
			s.Area[i+1] += math.Pi * w * (a + 3*b) / 4
			s.link[i] = 2 * math.Pi * mid * d.height(mid) / w
		}
	}
	s.build()
	for i := range s.volume {
		for j := range d.Layers + 1 {
			s.volume[i] += s.mass[i*(d.Layers+1)+j]
		}
	}
	return s, nil
}

func (d Drop) height(r float64) float64 {
	if d.Shape != Cap {
		return d.Height
	}
	ball := (d.Radius*d.Radius + d.Height*d.Height) / (2 * d.Height)
	return (d.Radius*d.Radius - r*r) / (math.Sqrt(ball*ball-r*r) + ball - d.Height)
}

// build makes the matrix of the diffusion on a net of triangles that follows the surface of the water, and the volume of each node.
// Row k of stiff has the entries (k, k-band) to (k, k).
func (s *State) build() {
	d, L := s.d, s.d.Layers+1
	n := len(s.R) * L
	s.stiff = make([][]float64, n)
	for k := range s.stiff {
		s.stiff[k] = make([]float64, L+2)
	}
	s.mass, s.fixed, s.Oxygen = make([]float64, n), make([]bool, n), make([]float64, n)
	for i := range s.R {
		for j := range L {
			k := i*L + j
			s.Oxygen[k] = 1
			rim := i == len(s.R)-1
			s.fixed[k] = d.Shape == Cap && (rim || j == L-1) || d.Shape == Film && j == L-1 || d.Shape == Gap && rim
		}
	}
	add := func(p [3]int) {
		var x, y [3]float64
		for m, k := range p {
			x[m], y[m] = s.R[k/L], s.H[k/L]*float64(k%L)/float64(d.Layers)
		}
		twice := float64((x[1]-x[0])*(y[2]-y[0])) - float64((x[2]-x[0])*(y[1]-y[0]))
		if twice <= 1e-14*d.Radius*d.Height { // at the rim of a drop some triangles have no area
			return
		}
		// Each node owns the water halfway to its neighbours. The weight is the length of the ring at the middle of the part that belongs to it.
		lo, hi := min(x[0], x[1], x[2]), max(x[0], x[1], x[2])
		ring := func(r float64) float64 {
			if d.Long {
				return 2
			}
			return 2 * math.Pi * r
		}
		near := func(r float64) float64 { return (3*r + lo + hi - r) / 4 }
		for a := range 3 {
			b, c := (a+1)%3, (a+2)%3
			s.mass[p[a]] += ring(near(x[a])) * twice / 6
			// The side from b to c lets through its weight times half the cotangent of the angle at a.
			w := ring((lo + hi) / 2)
			if x[b] == x[c] {
				w = ring(near(x[b]))
			}
			g := w * (float64((x[b]-x[a])*(x[c]-x[a])) + float64((y[b]-y[a])*(y[c]-y[a]))) / (2 * twice)
			s.stiff[p[b]][L+1] += g
			s.stiff[p[c]][L+1] += g
			far, first := max(p[b], p[c]), min(p[b], p[c])
			s.stiff[far][first-far+L+1] -= g
		}
	}
	for i := range len(s.R) - 1 {
		for j := range L - 1 {
			k := i*L + j
			add([3]int{k, k + L, k + L + 1})
			add([3]int{k, k + L + 1, k + 1})
		}
	}
}

// diffuse gives the oxygen one time step later, when the metal at place i uses it at the rate k[i] (m/s). An endless step gives the state of rest.
func (s *State) diffuse(k []float64, step float64) []float64 {
	L := s.d.Layers + 1
	n, band := len(s.mass), L+1
	x := make([]float64, n)
	low := make([][]float64, n)
	for p := range n {
		low[p] = make([]float64, band+1)
		if s.fixed[p] {
			x[p], low[p][band] = 1, 1
			continue
		}
		x[p] += s.mass[p] / step * s.Oxygen[p]
		for q := max(0, p-band); q <= p; q++ {
			a := s.d.D * s.stiff[p][q-p+band]
			if s.fixed[q] {
				x[p] -= a
				continue
			}
			low[p][q-p+band] = a
		}
		low[p][band] += s.mass[p] / step
		if p%L == 0 {
			low[p][band] += k[p/L] * s.Area[p/L]
		}
		// Neighbours after p with a fixed value.
		for q := p + 1; q <= min(n-1, p+band); q++ {
			if s.fixed[q] {
				x[p] -= s.d.D * s.stiff[q][p-q+band]
			}
		}
	}
	// Cholesky, inside the band.
	for p := range n {
		for q := max(0, p-band); q <= p; q++ {
			sum := low[p][q-p+band]
			for r := max(0, p-band); r < q; r++ {
				if r >= q-band {
					sum -= float64(low[p][r-p+band] * low[q][r-q+band])
				}
			}
			if q == p {
				low[p][band] = math.Sqrt(sum)
			} else {
				low[p][q-p+band] = sum / low[q][band]
			}
		}
	}
	for p := range n {
		for q := max(0, p-band); q < p; q++ {
			x[p] -= float64(low[p][q-p+band] * x[q])
		}
		x[p] /= low[p][band]
	}
	for p := n - 1; p >= 0; p-- {
		x[p] /= low[p][band]
		for q := max(0, p-band); q < p; q++ {
			x[q] -= float64(low[p][q-p+band] * x[p])
		}
	}
	return x
}

// Rest gives the oxygen at the metal and what arrives there, mol/(m2 s), after a long time, when the rate at the metal is the same everywhere.
func (s *State) Rest(rate float64) (at, arrive []float64) {
	k := make([]float64, len(s.R))
	for i := range k {
		k[i] = rate
	}
	x := s.diffuse(k, math.Inf(1))
	for i := range k {
		at = append(at, x[i*(s.d.Layers+1)])
		arrive = append(arrive, rate*s.d.Oxygen*at[i])
	}
	return at, arrive
}

// Conductivity of the water in S/m, from the diffusion constants of the salt (Nernst and Einstein).
func (d Drop) Conductivity() float64 { return F * F / RT * (dNa + dCl) * d.Salt }

// Step goes on by the time step, in seconds. All parts are implicit; only the film is that of the step before.
func (s *State) Step(step float64) error {
	if !(step > 0) {
		return fmt.Errorf("want a time step above 0")
	}
	n, L := len(s.R), s.d.Layers+1
	k, far, film := make([]float64, n), make([]float64, n), make([]float64, n)
	for i := range film {
		film[i] = iron * (s.d.Film + (1-s.d.Film)/(1+max(0, s.Excess[i])/basic))
	}
	var oxygen []float64
	for round := 0; ; round++ {
		if round == 200 {
			return fmt.Errorf("oxygen and potential do not settle at %g s", s.Time)
		}
		for i := range k {
			k[i] = s.d.Rate * math.Pow(10, -s.Volt[i]/slopeOxygen)
		}
		oxygen = s.diffuse(k, step)
		// The way of the oxygen to each place, as a resistance in s/m. With it the potential knows that more pull does not bring more oxygen.
		for i := range far {
			far[i] = max(0, 1-oxygen[i*L]) / (k[i] * oxygen[i*L])
		}
		old := append([]float64(nil), s.Volt...)
		if err := s.potential(film, far); err != nil {
			return err
		}
		change := 0.0
		for i := range old {
			change = max(change, math.Abs(s.Volt[i]-old[i]))
		}
		if change < 1e-10 {
			break
		}
	}
	s.Oxygen = oxygen

	// The ions. Excess moves with the constant of OH- where it is positive and with that of Fe++ where it is negative.
	iron0 := make([]float64, n)
	x := append([]float64(nil), s.Excess...)
	for i := range iron0 {
		iron0[i] = max(0, -x[i]) / 2
	}
	way := func(x float64) (w, slope float64) {
		if x > 0 {
			return dOH * x, dOH
		}
		return dFe * x, dFe
	}
	for round := 0; ; round++ {
		if round == 200 {
			return fmt.Errorf("the ions do not settle at %g s", s.Time)
		}
		t := newLine(n)
		for i := range x {
			w, slope := way(x[i])
			t.right[i] = -s.volume[i]*(x[i]-s.Excess[i])/step + s.Area[i]*(s.Take[i]-s.Give[i])/F
			t.diag[i] += s.volume[i] / step
			for _, j := range []int{i - 1, i + 1} {
				if j < 0 || j >= n {
					continue
				}
				g := s.link[min(i, j)]
				v, other := way(x[j])
				t.right[i] += float64(g * (v - w))
				t.diag[i] += g * slope
				if j < i {
					t.low[i] = -g * other
				} else {
					t.up[i] = -g * other
				}
			}
		}
		d := t.solve()
		change, size := 0.0, 1e-9
		for i := range x {
			x[i] += d[i]
			change, size = max(change, math.Abs(d[i])), max(size, math.Abs(x[i]))
		}
		if change < 1e-10*size {
			break
		}
	}
	iron1 := make([]float64, n)
	for i := range x {
		iron1[i] = max(0, -x[i]) / 2
	}
	for i := range x {
		fall := s.Area[i]*s.Give[i]/(2*F) - s.volume[i]*(iron1[i]-iron0[i])/step
		if i > 0 {
			fall += float64(s.link[i-1] * dFe * (iron1[i-1] - iron1[i]))
		}
		if i < n-1 {
			fall += float64(s.link[i] * dFe * (iron1[i+1] - iron1[i]))
		}
		s.Rust[i] += step * fall / s.Area[i]
		s.Gone[i] += step * s.Give[i] / (2 * F)
	}
	s.Excess = x
	s.Time += step
	return nil
}

// potential finds the voltage at each place, where the current that leaves the metal is the current that the water carries away.
func (s *State) potential(film, far []float64) error {
	n, c := len(s.R), s.d.Conductivity()
	full := 4 * F * s.d.Oxygen
	for range 500 {
		t := newLine(n)
		for i, v := range s.Volt {
			give := film[i] * math.Pow(10, v/slopeIron)
			k := s.d.Rate * math.Pow(10, -v/slopeOxygen)
			take := full * k / (1 + k*far[i])
			s.Give[i], s.Take[i] = give, take
			t.right[i] = s.Area[i] * (take - give)
			t.diag[i] = s.Area[i] * math.Ln10 * (give/slopeIron + take/(1+k*far[i])/slopeOxygen)
			for _, j := range []int{i - 1, i + 1} {
				if j < 0 || j >= n {
					continue
				}
				g := c * s.link[min(i, j)]
				t.right[i] += float64(g * (s.Volt[j] - v))
				t.diag[i] += g
				if j < i {
					t.low[i] = -g
				} else {
					t.up[i] = -g
				}
			}
		}
		change := 0.0
		for i, d := range t.solve() {
			d = max(-0.05, min(0.05, d))
			s.Volt[i] += d
			change = max(change, math.Abs(d))
		}
		if change < 1e-12 {
			return nil
		}
	}
	return fmt.Errorf("the potential does not settle at %g s", s.Time)
}

// line is a set of equations in which each place knows only its two neighbours.
type line struct{ low, diag, up, right []float64 }

func newLine(n int) line {
	return line{make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)}
}

func (t line) solve() []float64 {
	n := len(t.diag)
	for i := 1; i < n; i++ {
		f := t.low[i] / t.diag[i-1]
		t.diag[i] -= float64(f * t.up[i-1])
		t.right[i] -= float64(f * t.right[i-1])
	}
	x := t.right
	x[n-1] /= t.diag[n-1]
	for i := n - 2; i >= 0; i-- {
		x[i] = (x[i] - float64(t.up[i]*x[i+1])) / t.diag[i]
	}
	return x
}

// Total adds up a quantity for each square metre over the metal.
func (s *State) Total(q []float64) float64 {
	sum := 0.0
	for i, x := range q {
		sum += float64(x * s.Area[i])
	}
	return sum
}

// Inside gives the part of the total that lies within the radius r.
func (s *State) Inside(q []float64, r float64) float64 {
	sum, metal := 0.0, 0.0
	for i, x := range q {
		// The metal of place i ends where the areas up to i add up to a circle.
		metal += s.Area[i]
		edge := math.Sqrt(metal / math.Pi)
		if s.d.Long {
			edge = metal / 2
		}
		if edge <= r {
			sum += float64(x * s.Area[i])
			continue
		}
		before := metal - s.Area[i]
		part := math.Pi*r*r - before
		if s.d.Long {
			part = 2*r - before
		}
		return (sum + float64(x*part)) / s.Total(q)
	}
	return sum / s.Total(q)
}

// Border gives the place where the water changes from iron ions to hydroxide ions, and false when there is no such place.
func (s *State) Border() (float64, bool) {
	for i := len(s.R) - 1; i > 0; i-- {
		if a, b := s.Excess[i-1], s.Excess[i]; a < 0 && b >= 0 {
			return s.R[i-1] + (s.R[i]-s.R[i-1])*a/(a-b), true
		}
	}
	return 0, false
}
