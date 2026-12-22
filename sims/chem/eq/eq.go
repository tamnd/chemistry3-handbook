// Package eq finds the mixture at which reactions stop, from their constants K. The unknown is the extent of each
// reaction. When a reaction goes forward, its quotient Qr can only grow, so ln Qr - ln K crosses zero once between the
// two ends where a substance runs out, and halving finds the place. With more than one reaction, the package treats them
// in turn, again and again, until all of them agree. Each turn goes downhill in the Gibbs energy, which has one valley.
// Between the rounds it tries steps of Newton for all reactions together, because turns alone creep in a narrow valley.
//
// The gases and solutions are ideal. The package has no fmt, so that a WebAssembly bundle can use it.
package eq

import (
	"errors"
	"math"
)

// Phase says what counts as the activity of a substance.
type Phase int

const (
	Gas    Phase = iota // the partial pressure in bar
	Solute              // the concentration in mol/L
	Pure                // 1, as long as there is some: a solid, or the solvent
)

// R is the gas constant in L bar/(mol K).
const R = 0.0831446261815324

// Reaction has the change of each substance for one mole of reaction, negative for what is used up, and ln K.
type Reaction struct {
	Nu  []float64
	LnK float64
}

// Mix is a mixture: the amounts in mol, the phase of each substance and the room that they have.
type Mix struct {
	N     []float64
	Phase []Phase
	P     float64 // bar; the gases stay at this pressure, when it is above 0
	V     float64 // L; the volume of the solution, and of the gases when P is 0
	T     float64 // K; for the gases at a fixed volume
}

var (
	errMix  = errors.New("eq: want finite amounts of 0 or more, and a pressure or a volume and a temperature above 0")
	errNu   = errors.New("eq: want one coefficient for each substance, something on both sides, and a finite ln K")
	errStop = errors.New("eq: the reactions do not come to an end")
)

func good(x float64) bool { return x > 0 && !math.IsInf(x, 0) }

func (m Mix) check(rs []Reaction) error {
	if len(m.N) == 0 || len(m.Phase) != len(m.N) {
		return errMix
	}
	for i, n := range m.N {
		if !(n >= 0) || math.IsInf(n, 0) {
			return errMix
		}
		if m.Phase[i] == Solute && !good(m.V) || m.Phase[i] == Gas && !good(m.P) && !(m.P == 0 && good(m.V) && good(m.T)) {
			return errMix
		}
	}
	for _, r := range rs {
		used, made := false, false
		for _, v := range r.Nu {
			used, made = used || v < 0, made || v > 0
			if math.IsNaN(v) || math.IsInf(v, 0) {
				return errNu
			}
		}
		if len(r.Nu) != len(m.N) || !used || !made || math.IsNaN(r.LnK) || math.IsInf(r.LnK, 0) {
			return errNu
		}
	}
	return nil
}

// LnActivity gives ln a of each substance. An amount of 0 gives minus infinity, and a pure substance gives 0.
func (m Mix) LnActivity() []float64 {
	gas := 0.0
	for i, n := range m.N {
		if m.Phase[i] == Gas {
			gas += n
		}
	}
	a := make([]float64, len(m.N))
	for i, n := range m.N {
		switch {
		case m.Phase[i] == Pure:
		case m.Phase[i] == Solute:
			a[i] = math.Log(n / m.V)
		case m.P > 0 && n == 0:
			a[i] = math.Inf(-1)
		case m.P > 0:
			a[i] = math.Log(n/gas) + math.Log(m.P)
		default:
			a[i] = math.Log(n * R * m.T / m.V)
		}
	}
	return a
}

// LnQ gives ln Qr of a reaction in the mixture.
func (m Mix) LnQ(r Reaction) float64 {
	q := 0.0
	for i, a := range m.LnActivity() {
		if r.Nu[i] != 0 {
			q += float64(r.Nu[i] * a)
		}
	}
	return q
}

// Limits gives the smallest and the largest extent, where a substance runs out.
func (m Mix) Limits(r Reaction) (lo, hi float64) {
	lo, hi = math.Inf(-1), math.Inf(1)
	for i, v := range r.Nu {
		if v > 0 {
			lo = max(lo, -m.N[i]/v)
		} else if v < 0 {
			hi = min(hi, -m.N[i]/v)
		}
	}
	return lo + 0, hi + 0
}

// Go moves the mixture by an extent. What runs out at a limit is 0 exactly.
func (m Mix) Go(r Reaction, extent float64) Mix {
	n := make([]float64, len(m.N))
	for i, v := range r.Nu {
		n[i] = m.N[i]
		if v == 0 {
			continue
		}
		if extent == -m.N[i]/v {
			n[i] = 0
		} else {
			n[i] = max(0, n[i]+float64(v*extent))
		}
	}
	m.N = n
	return m
}

// one lets a single reaction run to its end and gives the mixture there. It first finds the nearer end and then halves the
// logarithm of the distance from it, so that a trace of a substance keeps all its digits.
func (m Mix) one(r Reaction) Mix {
	lo, hi := m.Limits(r)
	if lo == 0 && hi == 0 {
		return m // on both sides something is missing
	}
	above := func(x Mix) bool { return x.LnQ(r) > r.LnK }
	if a := m.Go(r, lo); above(a) {
		return a // a pure substance is gone before the balance is there
	}
	if b := m.Go(r, hi); b.LnQ(r) < r.LnK {
		return b
	}
	base, sign := m.Go(r, lo), 1.0
	if !above(m.Go(r, lo+(hi-lo)/2)) {
		base, sign = m.Go(r, hi), -1
	}
	small, large := math.Log(math.SmallestNonzeroFloat64), math.Log((hi-lo)/2)
	for range 200 {
		mid := small + (large-small)/2
		if mid == small || mid == large {
			break
		}
		if above(base.Go(r, sign*math.Exp(mid))) == (sign > 0) {
			large = mid
		} else {
			small = mid
		}
	}
	return base.Go(r, sign*math.Exp(small+(large-small)/2))
}

// off gives ln Qr - ln K of each reaction and the largest of them without its sign.
func (m Mix) off(rs []Reaction) (each []float64, worst float64) {
	for _, r := range rs {
		d := m.LnQ(r) - r.LnK
		each = append(each, d)
		worst = max(worst, math.Abs(d))
	}
	return each, worst
}

// together takes steps of Newton for all reactions at once. A step goes at most nine tenths of the way to the place where
// a substance runs out, and it becomes shorter until the worst reaction comes nearer to its K.
func (m Mix) together(rs []Reaction) Mix {
	for range 50 {
		each, worst := m.off(rs)
		if !(worst > 1e-14) || math.IsInf(worst, 0) {
			return m
		}
		gas := 0.0
		for i, n := range m.N {
			if m.Phase[i] == Gas {
				gas += n
			}
		}
		// The slope of ln Qr of the reaction i with the extent of the reaction j, and the right side in the last column.
		t := make([][]float64, len(rs))
		for i, a := range rs {
			t[i] = make([]float64, len(rs)+1)
			for j, b := range rs {
				grow := 0.0
				for k, v := range b.Nu {
					if m.Phase[k] == Gas {
						grow += v
					}
				}
				for k, v := range a.Nu {
					if m.Phase[k] == Pure || v == 0 {
						continue
					}
					t[i][j] += v * b.Nu[k] / m.N[k]
					if m.Phase[k] == Gas && m.P > 0 {
						t[i][j] -= v * grow / gas
					}
				}
			}
			t[i][len(rs)] = -each[i]
		}
		step := solve(t)
		change, part := make([]float64, len(m.N)), 1.0
		for i := range m.N {
			for j, b := range rs {
				change[i] += float64(b.Nu[i] * step[j])
			}
			if change[i] < 0 {
				part = min(part, -0.9*m.N[i]/change[i])
			}
		}
		next, better := m, false
		for try := 0; try < 40 && !better; try++ {
			next.N = make([]float64, len(m.N))
			for i, n := range m.N {
				next.N[i] = n + float64(part*change[i])
			}
			_, w := next.off(rs)
			better = w < worst
			part /= 2
		}
		if !better {
			return m
		}
		m = next
	}
	return m
}

// solve gives the answer of the linear equations of the table t, by the method of Gauss. The answer has no finite numbers
// when the equations do not fix it.
func solve(t [][]float64) []float64 {
	n := len(t)
	for i := range n {
		best := i
		for k := i; k < n; k++ {
			if math.Abs(t[k][i]) > math.Abs(t[best][i]) {
				best = k
			}
		}
		t[i], t[best] = t[best], t[i]
		for k := range n {
			if k == i {
				continue
			}
			f := t[k][i] / t[i][i]
			for j := i; j <= n; j++ {
				t[k][j] -= float64(f * t[i][j])
			}
		}
	}
	x := make([]float64, n)
	for i := range x {
		x[i] = t[i][n] / t[i][i]
	}
	return x
}

// rest says that each reaction has Qr = K, or lacks a substance that it needs to come nearer.
func (m Mix) rest(rs []Reaction) bool {
	each, _ := m.off(rs)
	for i, r := range rs {
		lo, hi := m.Limits(r)
		if d := each[i]; !(math.Abs(d) < 1e-6 || d > 0 && lo == 0 || d < 0 && hi == 0 || lo == 0 && hi == 0) {
			return false
		}
	}
	return true
}

func (m Mix) finite() bool {
	for _, n := range m.N {
		if math.IsNaN(n) || math.IsInf(n, 0) {
			return false
		}
	}
	return true
}

// Solve gives the mixture in which each reaction has Qr = K, or cannot go on because a substance is gone.
// Reactions that together make something from nothing, or that contradict each other, have no such mixture and give an error.
func (m Mix) Solve(rs ...Reaction) (Mix, error) {
	if err := m.check(rs); err != nil {
		return m, err
	}
	for range 5000 {
		next, total := m, 0.0
		for _, r := range rs {
			next = next.one(r)
		}
		if len(rs) > 1 {
			next = next.together(rs)
			if _, worst := next.off(rs); worst < 1e-11 && next.finite() {
				return next, nil
			}
		}
		moved := 0.0
		for i, n := range next.N {
			total = max(total, n)
			if d := math.Abs(n - m.N[i]); d > 0 {
				moved = max(moved, d/max(n, m.N[i]))
			}
		}
		m = next
		if !m.finite() {
			return m, errStop
		}
		if len(rs) == 1 {
			return m, nil
		}
		if moved < 1e-12 {
			if !m.rest(rs) {
				return m, errStop
			}
			return m, nil
		}
	}
	return m, errStop
}

// Gibbs gives the energy that the mixture brings down, divided by RT, up to a constant: the sum of n ln a, less the extent
// of each reaction times its ln K. At a fixed pressure it is the Gibbs energy. At a fixed volume it is the Helmholtz
// energy, and each mole of gas or solute gives one less.
func (m Mix) Gibbs(extents []float64, rs []Reaction) float64 {
	g := 0.0
	for i, a := range m.LnActivity() {
		if m.N[i] == 0 || m.Phase[i] == Pure {
			continue
		}
		if m.Phase[i] == Solute || m.P == 0 {
			a--
		}
		g += float64(m.N[i] * a)
	}
	for i, r := range rs {
		g -= float64(extents[i] * r.LnK)
	}
	return g
}
