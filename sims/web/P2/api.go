// Command P2 is the WebAssembly bundle of the simulations of P2 for the moving figures of the site
// (docs/plan/42-figures-and-code.md). Built with GOOS=js GOARCH=wasm, it puts one object for each simulation on
// globalThis.chbSim and then calls globalThis.chbSimReady("P2"), if the page has defined it:
//
//	chbSim.oneByOne.curve(c0, m0, k0, k1, end, count)            the vitamin C clock from the rate equations
//	chbSim.oneByOne.formula(c0, m0, k0)                          the switching time c0/(k0 m0^2)
//	chbSim.oneByOne.switch(c0, m0, k0, k1)                       the switching time of the curve
//	chbSim.oneByOne.box(c0, m0, k0, k1, n, seed, run, end, count)  one box with n molecules of vitamin C
//	chbSim.oneByOne.boxSwitch(c0, m0, k0, k1, n, seed, run)      the switching time of that box
//	chbSim.collide.frames(a, b, side, T, ea, seed, run, end, count)  a crowd of a discs of A and b of B
//	chbSim.collide.k(n, side, T, ea)                             the constant of collision theory for n discs, nm^2/ps
//	chbSim.collide.left(a, b, side, k, end, count)               the discs of A left by the smooth rate law
//	chbSim.twoBlocks.trace(a, b, qa, qb, seed, run, steps)       the packets in solid A at each step, from 0 to steps
//	chbSim.twoBlocks.places(a, b, qa, qb, seed, run, steps)      the packets at each of the a + b places after the steps
//	chbSim.twoBlocks.shares(a, b, q)                             the part of the arrangements for each split of q packets
//	chbSim.blood.state(base, kpa, acid, open)                    the buffer of the blood after the acid; open is 0 or 1
//	chbSim.blood.curve(base, kpa, end, count)                    the pH closed and open for count amounts of acid
//	chbSim.paintedIons.trace(water, layer, swap, seed, minutes)   the painted ions in the water after each minute
//	chbSim.paintedIons.places(water, layer, swap, seed, minutes)  the ion at each place after the minutes
//
// For oneByOne the concentrations are in mmol/L, the constants in L/(mmol s) and the times in s. curve and box give a Float64Array
// with three numbers (iodide, iodine, vitamin C) for each of count times from 0 to end: concentrations from curve,
// and whole numbers of molecules from box.
//
// For collide the side is in nm, T in K, ea in kJ/mol and the times in ps. frames gives a Float64Array with 4 + 3(a + b)
// numbers for each of count times from 0 to end: the collisions so far, those of A with B, those with enough energy, and
// the discs of A that are left, and then x, y and the kind of each disc (0 A, 1 B, 2 C, 3 D). left gives one number for
// each time.
//
// For blood the concentrations are in mmol/L and the pressure in kPa. state gives pH, HCO3-, CO2, H3O+, the buffer
// capacity and the CO2 that has left the water.
//
// For paintedIons all ions of the water are painted at the start. trace gives two numbers for each minute from 0: the count
// of the game, and the mean that the law expects. places gives one number for each place, first those in the water and then
// those in the layer: 1 for a painted ion, plus 2 if it has never been out of the water, plus 4 if it came in the last minute.
//
// The others give a number. A call with bad arguments gives null. The functions run the models in
// the model folder of each simulation (sims/P2/one-by-one, collide, two-blocks, blood, painted-ions), the code that the tests of those
// packages check, and web_test.go checks the bundle in Node against the same models run natively.
//
// The bundle uses no fmt and no encoding/json, so that it stays small.
package main

import (
	"errors"

	collide "github.com/tamnd/chemistry3-handbook/sims/P2/collide/model"
	clock "github.com/tamnd/chemistry3-handbook/sims/P2/one-by-one/model"
	blocks "github.com/tamnd/chemistry3-handbook/sims/P2/two-blocks/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/discs"
)

// The most that one call may take, so that a page does not stop for long: times, molecules of vitamin C, discs,
// collisions that the theory expects in a run, places of two solids, packets, and steps.
const (
	mostTimes     = 5000
	mostMolecules = 5000
	mostDiscs     = 500
	mostHits      = 200000
	mostPlaces    = 1000
	mostPackets   = 5000
	mostSteps     = 100000
)

var errArgs = errors.New("bad arguments")

func times(end float64, count int) ([]float64, error) {
	if count < 2 || count > mostTimes || !(end > 0 && end < 1e9) {
		return nil, errArgs
	}
	out := make([]float64, count)
	for i := range out {
		out[i] = end * float64(i) / float64(count-1)
	}
	return out, nil
}

func clockCurve(c clock.Clock, end float64, count int) ([]float64, error) {
	ts, err := times(end, count)
	if err != nil {
		return nil, err
	}
	y, err := c.Curve(ts)
	if err != nil {
		return nil, err
	}
	out := make([]float64, 0, 3*count)
	for _, v := range y {
		out = append(out, v[clock.Iodide], v[clock.Iodine], v[clock.VitaminC])
	}
	return out, nil
}

func clockFormula(c0, m0, k0 float64) (float64, error) {
	if !(c0 > 0 && m0 > 0 && k0 > 0) {
		return 0, errArgs
	}
	return clock.Clock{C0: c0, M0: m0, K0: k0}.Formula(), nil
}

func clockBox(c clock.Clock, n, seed, run int, end float64, count int) ([]float64, error) {
	ts, err := times(end, count)
	if err != nil || n > mostMolecules || seed < 0 || run < 0 {
		return nil, errArgs
	}
	y, err := c.Run(n, uint64(seed), uint64(run), ts)
	if err != nil {
		return nil, err
	}
	out := make([]float64, 0, 3*count)
	for _, v := range y {
		out = append(out, float64(v[clock.Iodide]), float64(v[clock.Iodine]), float64(v[clock.VitaminC]))
	}
	return out, nil
}

func clockBoxSwitch(c clock.Clock, n, seed, run int) (float64, error) {
	if n > mostMolecules || seed < 0 || run < 0 {
		return 0, errArgs
	}
	return c.RunSwitch(n, uint64(seed), uint64(run))
}

func crowdFrames(a, b int, side, T, ea float64, seed, run int, end float64, count int) ([]float64, error) {
	ts, err := times(end, count)
	if err != nil || a < 0 || b < 0 || a > mostDiscs || b > mostDiscs || a+b > mostDiscs || seed < 0 || run < 0 {
		return nil, errArgs
	}
	c, err := collide.NewCrowd(a, b, 0, side, collide.Radius, collide.Mass, T, ea, uint64(seed), uint64(run))
	if err != nil {
		return nil, err
	}
	z := collide.MeetRate(collide.Radius, collide.Mass, T, discs.Cover(c.N, side, collide.Radius))
	if !(z*float64(c.N*c.N)/(2*side*side)*end < mostHits) {
		return nil, errArgs
	}
	out := make([]float64, 0, count*(4+3*c.N))
	for _, t := range ts {
		c.Run(t)
		out = append(out, float64(c.Hits), float64(c.Meetings), float64(c.Reactions), float64(c.Count[collide.A]))
		for i, kind := range c.Kind {
			x, y := c.Place(i)
			out = append(out, x, y, float64(kind))
		}
	}
	return out, nil
}

func crowdK(n int, side, T, ea float64) (float64, error) {
	if n < 2 || !(side > 0 && T > 0 && ea >= 0) {
		return 0, errArgs
	}
	phi := discs.Cover(n, side, collide.Radius)
	if !(phi < 0.4) {
		return 0, errArgs
	}
	return collide.MeetRate(collide.Radius, collide.Mass, T, phi) * collide.Share(ea, T), nil
}

func crowdLeft(a, b int, side, k, end float64, count int) ([]float64, error) {
	ts, err := times(end, count)
	if err != nil || a < 1 || b < 1 || !(side > 0 && k >= 0) {
		return nil, errArgs
	}
	out := make([]float64, count)
	for i, t := range ts {
		out[i] = collide.Left(float64(a), float64(b), k/(side*side), t)
	}
	return out, nil
}

func newBlocks(a, b, qa, qb, seed, run, steps int) (*blocks.Blocks, error) {
	if a < 1 || b < 1 || qa < 0 || qb < 0 || a > mostPlaces || b > mostPlaces || qa > mostPackets || qb > mostPackets ||
		seed < 0 || run < 0 || steps < 0 || steps > mostSteps {
		return nil, errArgs
	}
	return blocks.New(a, b, qa, qb, uint64(seed), uint64(run))
}

func blocksTrace(a, b, qa, qb, seed, run, steps int) ([]float64, error) {
	s, err := newBlocks(a, b, qa, qb, seed, run, steps)
	if err != nil {
		return nil, err
	}
	out := make([]float64, steps+1)
	out[0] = float64(s.QA)
	for i := range steps {
		s.Step()
		out[i+1] = float64(s.QA)
	}
	return out, nil
}

func blocksPlaces(a, b, qa, qb, seed, run, steps int) ([]float64, error) {
	s, err := newBlocks(a, b, qa, qb, seed, run, steps)
	if err != nil {
		return nil, err
	}
	s.Run(steps)
	out := make([]float64, len(s.N))
	for i, n := range s.N {
		out[i] = float64(n)
	}
	return out, nil
}

func blocksShares(a, b, q int) ([]float64, error) {
	if a < 1 || b < 1 || q < 0 || a > mostPlaces || b > mostPlaces || q > mostPackets {
		return nil, errArgs
	}
	return blocks.Shares(a, b, q), nil
}
