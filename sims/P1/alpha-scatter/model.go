package main

import "math"

// coulomb is e^2/(4 pi eps0) in MeV fm: 1.602176634e-19 C / (4 pi * 8.8541878188e-12 F/m), times 1e9.
const coulomb = 1.4399645

// atom is a ball of positive charge with Z elementary charges and the radius R, in a neutral atom with the radius A.
// Lengths are in fm (1e-15 m). R = 0 is a charge in one point. The electrons have no push of their own: they only end
// the push at A. The atom stays at rest, and the particle has two elementary charges.
type atom struct{ Z, R, A float64 }

// push is the force on the particle at the distance r, divided by r, in MeV/fm^2.
func (a atom) push(r float64) float64 {
	if r >= a.A {
		return 0
	}
	k := 2 * a.Z * coulomb
	if r < a.R {
		return k / (a.R * a.R * a.R)
	}
	return k / (r * r * r)
}

// hill is the potential energy at the distance r, in MeV, when it is 0 at A and beyond.
func (a atom) hill(r float64) float64 {
	k := 2 * a.Z * coulomb
	switch {
	case r >= a.A:
		return 0
	case r >= a.R:
		return k/r - k/a.A
	}
	return k*(1.5-0.5*(r/a.R)*(r/a.R))/a.R - k/a.A
}

// state is a place in fm and a velocity in units of the speed far away.
type state struct{ x, y, vx, vy float64 }

// path steps a particle with the energy e (MeV) through the atom, from the place where it enters. The straight line of
// its first motion passes the centre at the distance p. The equation is d2x/ds2 = push(r) x / (2 e), with s the time
// times the speed far away; the method is Runge and Kutta, order 4. A step is a part h of the distance from the centre.
// See, when it is not nil, gets each state.
func (a atom) path(p, e, h float64, see func(state)) state {
	q := state{-math.Sqrt(a.A*a.A - p*p), p, 1, 0}
	rate := func(q state) state {
		f := a.push(math.Hypot(q.x, q.y)) / (2 * e)
		return state{q.vx, q.vy, f * q.x, f * q.y}
	}
	add := func(q, d state, t float64) state {
		return state{q.x + d.x*t, q.y + d.y*t, q.vx + d.vx*t, q.vy + d.vy*t}
	}
	for {
		if see != nil {
			see(q)
		}
		r := math.Hypot(q.x, q.y)
		if r >= a.A*(1-1e-12) && q.x*q.vx+q.y*q.vy > 0 {
			return q
		}
		// Inside a ball the force changes over the size of the ball and not over the distance from the centre.
		t := h * max(r, 0.5*a.R)
		k1 := rate(q)
		k2 := rate(add(q, k1, t/2))
		k3 := rate(add(q, k2, t/2))
		k4 := rate(add(q, k3, t))
		q = state{
			q.x + t/6*(k1.x+2*k2.x+2*k3.x+k4.x), q.y + t/6*(k1.y+2*k2.y+2*k3.y+k4.y),
			q.vx + t/6*(k1.vx+2*k2.vx+2*k3.vx+k4.vx), q.vy + t/6*(k1.vy+2*k2.vy+2*k3.vy+k4.vy),
		}
	}
}

// turn is the angle in degrees between the first and the last direction.
func (a atom) turn(p, e, h float64) float64 {
	q := a.path(p, e, h, nil)
	return math.Atan2(q.vy, q.vx) * 180 / math.Pi
}

// nearest is the distance from the centre at which a particle that goes straight at a point charge turns back, without
// the electrons: 2 Z e^2/(4 pi eps0 e).
func nearest(z, e float64) float64 { return 2 * z * coulomb / e }

// miss is the distance p for which a point charge turns the particle by the angle, by the formula of Rutherford (1911).
func miss(z, e, angle float64) float64 {
	return nearest(z, e) / 2 / math.Tan(angle*math.Pi/360)
}

// rutherford is the part of the particles that goes into each unit of solid angle at the angle, for m atoms in the unit
// of area: (b/4)^2 m / sin^4(angle/2), with b = nearest.
func rutherford(z, e, m, angle float64) float64 {
	b, s := nearest(z, e), math.Sin(angle*math.Pi/360)
	return m * b * b / 16 / (s * s * s * s)
}

// largest is the largest turn that a ball can give, over all the distances p, in degrees.
func (a atom) largest(e, h float64) float64 {
	best := 0.0
	for i := range 201 {
		best = max(best, a.turn(min(1.5*a.R*float64(i)/200+1e-6, 0.9999*a.A), e, h))
	}
	return best
}
