// Package model is the vitamin C clock, first with the smooth rate equations and then with single molecules. The command
// sims/P2/one-by-one and the WebAssembly bundle of P2 run it.
//
// Two steps make the clock (R. Kerr, W. M. Thomson and D. J. Smith, Royal Society Open Science 6, 181367, 2019):
//
//	slow  2 I- -> I2        hydrogen peroxide, in large excess, oxidizes iodide; rate k0 [I-]^2
//	fast  I2 + C -> 2 I-    vitamin C, C, reduces the iodine at once; rate k1 [I2] [C]
//
// While vitamin C is left, the iodine stays near zero and the liquid is clear. When the vitamin C is gone, the iodine
// stays and the starch turns blue. The amount of iodine atoms, m0 = [I-] + 2 [I2], does not change. The peroxide and
// the starch are not in the model. All the concentrations are in mmol/L here, and the constants in L/(mmol s).
package model

import (
	"errors"
	"math"

	"github.com/tamnd/chemistry3-handbook/sims/chem/kin"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The start values of the program: the mixture of the third row of Table 1 of the paper with its fitted constant,
// 0.57 L/(mol s). The paper only says that k1 is much larger than k0; the ratio 10000 is a choice of this program.
const (
	C0 = 3.263    // vitamin C, mmol/L
	M0 = 6.8718   // iodine atoms, mmol/L
	K0 = 0.57e-3  // L/(mmol s)
	K1 = 1e4 * K0 // L/(mmol s)
)

// The numbers of the species in the network.
const (
	Iodide = iota
	Iodine
	VitaminC
	Used // dehydroascorbic acid, what vitamin C becomes
)

// Clock is a mixture: vitamin C, iodine atoms (all as iodide at the start) and the two constants.
type Clock struct{ C0, M0, K0, K1 float64 }

var errArgs = errors.New("bad arguments")

// Net gives the two steps as a network.
func (c Clock) Net() (*kin.Network, error) {
	if !(c.C0 > 0 && c.M0 > 0 && c.K0 > 0 && c.K1 > 0) || math.IsInf(c.C0+c.M0+c.K0+c.K1, 0) {
		return nil, errArgs
	}
	w := &kin.Network{Species: []string{"I-", "I2", "C", "D"}}
	if err := w.Add("2 I- -> I2", c.K0); err != nil {
		return nil, err
	}
	return w, w.Add("I2 + C -> 2 I- + D", c.K1)
}

func (c Clock) start() []float64 { return []float64{c.M0, 0, c.C0, 0} }

// Curve gives the concentrations at the times, which start at 0, from the rate equations.
func (c Clock) Curve(times []float64) ([][]float64, error) {
	w, err := c.Net()
	if err != nil {
		return nil, err
	}
	out, _, err := kin.Solve(w, c.start(), times, kin.Options{Rel: 1e-8, Abs: 1e-10})
	return out, err
}

// Switch is the moment when the smooth curve has as much iodine as vitamin C.
func (c Clock) Switch() (float64, error) {
	w, err := c.Net()
	if err != nil {
		return 0, err
	}
	at := math.NaN()
	_, err = kin.Follow(w, c.start(), 0, 100*c.Formula(), kin.Options{Rel: 1e-8, Abs: 1e-10}, func(d *kin.Dense) bool {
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

// Formula is the switching time of the paper, eq. (4.13) with no iodine at the start: t = c0/(k0 m0^2). The slow step
// uses up vitamin C at the steady rate k0 m0^2.
func (c Clock) Formula() float64 { return c.C0 / (c.K0 * c.M0 * c.M0) }

// Size gives the number of molecules of 1 mmol/L in a volume that holds n molecules of vitamin C at the start.
func (c Clock) Size(n int) float64 { return float64(n) / c.C0 }

// Molecules gives a volume with n molecules of vitamin C and the whole number of iodide ions that is nearest to the
// mixture.
func (c Clock) Molecules(n int, seed, run uint64) (*kin.Counts, error) {
	w, err := c.Net()
	if err != nil {
		return nil, err
	}
	if n < 1 {
		return nil, errArgs
	}
	size := c.Size(n)
	ions := int(math.Round(c.M0 * size))
	if ions < 2 {
		return nil, errors.New("fewer than two iodide ions")
	}
	return kin.NewCounts(w, []int{ions, 0, n, 0}, size, stat.Rand(seed, run))
}

// Run gives the counts of the species at the times in one run with single molecules.
func (c Clock) Run(n int, seed, run uint64, times []float64) ([][]int, error) {
	k, err := c.Molecules(n, seed, run)
	if err != nil {
		return nil, err
	}
	return k.Sample(times), nil
}

// RunSwitch is the moment of one run when the box first has as many iodine molecules as vitamin C molecules, the same
// rule as Switch.
func (c Clock) RunSwitch(n int, seed, run uint64) (float64, error) {
	k, err := c.Molecules(n, seed, run)
	if err != nil {
		return 0, err
	}
	for k.N[Iodine] < k.N[VitaminC] {
		if k.Next(math.MaxFloat64) < 0 {
			return 0, errors.New("the clock does not switch")
		}
	}
	return k.T, nil
}

// Law gives the mean and the standard deviation of RunSwitch when the fast step takes no time. Each slow event then
// uses one molecule of vitamin C and gives its two iodide ions back, and the event number n makes the iodine that is
// level with the last vitamin C. So the switch is the sum of n waiting times with the exponential law of one rate,
// r = k0 M (M - 1)/size for M iodide ions: the mean is n/r and the standard deviation sqrt(n)/r.
func (c Clock) Law(n int) (mean, sd float64) {
	size := c.Size(n)
	m := math.Round(c.M0 * size)
	r := c.K0 * m * (m - 1) / size
	return float64(n) / r, math.Sqrt(float64(n)) / r
}
