// Package model is the vitamin C clock for one glass, with iodine molecules at the start, a temperature and two laws for
// the slow step. The command sims/P2/vitamin-c-clock runs it. It has no fmt, so that a moving figure can run it too.
//
// The fast step is the same in both laws. Vitamin C, C, reduces the iodine at once:
//
//	I2 + C -> 2 I- + D
//
// Law2019 (R. Kerr, W. M. Thomson and D. J. Smith, Royal Society Open Science 6, 181367, 2019). Hydrogen peroxide is in
// large excess and hides in the constant ks:
//
//	2 I- -> I2              rate ks [I-]^2
//
// Law2025 (A. A. Alsaleh, D. J. Smith and S. Jabbari, arXiv 2408.04108v2). The peroxide, P, makes hypoiodous acid, Q,
// and that makes the iodine:
//
//	I- + P -> Q             rate k2 [I-] [P], the slow part
//	I- + Q -> I2            rate k3 [I-] [Q]
//	Q + P -> I-             rate k4 [Q] [P]
//
// The iodine atoms, m0 = [I-] + [Q] + 2 [I2], keep their number. All concentrations are in mmol/L and all constants in
// L/(mmol s).
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/kin"
)

// Law is the law of the slow step.
type Law int

const (
	Law2019 Law = iota
	Law2025
)

const (
	KS = 0.57e-3   // ks of the paper of 2019, L/(mmol s)
	K2 = 0.0663e-3 // k2 of the paper of 2025, L/(mmol s)

	// Both papers put water at 40 °C in the glass, so their constants are taken for 40 °C.
	TRef = 40.0 // °C

	// Ea of the slow step is an assumption of this program: 56 kJ/mol, from teaching texts on peroxide and iodide.
	Ea = 56e3 // J/mol

	R    = 8.314462618 // J/(mol K)
	Zero = 273.15      // K at 0 °C

	// The papers say that the other steps are much faster and give no value. These ratios are choices of this program.
	// With them the switch is within 1 percent of the formula of the paper.
	Fast2019 = 1e4 // k1/ks
	Fast2025 = 1e5 // k3/k2, with k4 = k2 and k1 = 100 k3
)

// Clock is one mixture.
type Clock struct {
	Law            Law
	C0, B0, M0, P0 float64 // vitamin C, iodine molecules, iodine atoms (with those of B0) and peroxide, mmol/L
	T              float64 // °C
	K              float64 // ks or k2 at TRef, L/(mmol s)
	Ea             float64 // J/mol
	Fast           float64 // k1/ks, or k3/k2
}

// New gives a mixture with the constants of the law.
func New(l Law, c0, b0, m0, p0, t float64) Clock {
	c := Clock{Law: l, C0: c0, B0: b0, M0: m0, P0: p0, T: t, K: KS, Ea: Ea, Fast: Fast2019}
	if l == Law2025 {
		c.K, c.Fast = K2, Fast2025
	}
	return c
}

// Species of the network. Law2019 has only the first four.
const (
	Iodide = iota
	Iodine
	VitaminC
	Used // dehydroascorbic acid
	Peroxide
	Acid // hypoiodous acid
)

var (
	errArgs = errors.New("the amounts must be positive, with less iodine than vitamin C and at most half the atoms in molecules")
	errPoor = errors.New("the peroxide runs out before the vitamin C")
)

func (c Clock) check() error {
	if !(c.C0 > c.B0 && c.B0 >= 0 && c.M0 >= 2*c.B0 && c.M0 > 0 && c.K > 0 && c.Fast > 0 && c.T > -Zero && c.Ea >= 0) ||
		math.IsInf(c.C0+c.M0+c.K+c.Fast+c.T+c.Ea+c.P0, 0) || c.Law != Law2019 && c.Law != Law2025 {
		return errArgs
	}
	if c.Law == Law2025 && !(c.P0 > c.C0-c.B0) {
		return errPoor
	}
	return nil
}

// Rate is the constant of the slow step at the temperature of the glass, by the law of Arrhenius from TRef.
func (c Clock) Rate() float64 {
	return c.K * math.Exp(-c.Ea/R*(1/(c.T+Zero)-1/(TRef+Zero)))
}

// Net gives the steps as a network, with the species in the order of the constants above.
func (c Clock) Net() (*kin.Network, error) {
	if err := c.check(); err != nil {
		return nil, err
	}
	w := &kin.Network{Species: []string{"I-", "I2", "C", "D"}}
	type step struct {
		s string
		k float64
	}
	k := c.Rate()
	steps := []step{{"2 I- -> I2", k}, {"I2 + C -> 2 I- + D", c.Fast * k}}
	if c.Law == Law2025 {
		w.Species = append(w.Species, "P", "Q")
		steps = []step{{"I- + P -> Q", k}, {"I- + Q -> I2", c.Fast * k}, {"Q + P -> I-", k}, {"I2 + C -> 2 I- + D", 100 * c.Fast * k}}
	}
	for _, s := range steps {
		if err := w.Add(s.s, s.k); err != nil {
			return nil, err
		}
	}
	return w, nil
}

func (c Clock) start() []float64 {
	y := []float64{c.M0 - 2*c.B0, c.B0, c.C0, 0}
	if c.Law == Law2025 {
		y = append(y, c.P0, 0)
	}
	return y
}

var options = kin.Options{Rel: 1e-8, Abs: 1e-10}

// Curve gives the concentrations at the times, which start at 0.
func (c Clock) Curve(times []float64) ([][]float64, error) {
	w, err := c.Net()
	if err != nil {
		return nil, err
	}
	y, _, err := kin.Solve(w, c.start(), times, options)
	return y, err
}

// Switch is the moment when there is as much iodine as vitamin C.
func (c Clock) Switch() (float64, error) {
	w, err := c.Net()
	if err != nil {
		return 0, err
	}
	at := math.NaN()
	_, err = kin.Follow(w, c.start(), 0, 100*c.Formula(), options, func(d *kin.Dense) bool {
		if d.Y1[Iodine] < d.Y1[VitaminC] {
			return true
		}
		lo, hi := d.T0, d.T1
		for range 60 {
			m := (lo + hi) / 2
			if y := d.At(m); y[Iodine] < y[VitaminC] {
				lo = m
			} else {
				hi = m
			}
		}
		at = hi
		return false
	})
	if err != nil {
		return 0, err
	}
	if math.IsNaN(at) {
		return 0, errors.New("the clock does not switch")
	}
	return at, nil
}

// Formula is the switching time for fast steps with no delay. For Law2019 it is (c0 - b0)/(ks m0^2), the formula of the
// paper. For Law2025 it is ln(p0/(p0 + b0 - c0))/(k2 m0), eq. (32) of the paper, which becomes (c0 - b0)/(k2 m0 p0),
// eq. (76), when there is much more peroxide than vitamin C.
func (c Clock) Formula() float64 {
	if c.Law == Law2019 {
		return (c.C0 - c.B0) / (c.Rate() * c.M0 * c.M0)
	}
	return math.Log(c.P0/(c.P0+c.B0-c.C0)) / (c.Rate() * c.M0)
}
