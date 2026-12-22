// Command P2 is the WebAssembly bundle of the simulations of P2 for the moving figures of the site
// (docs/plan/42-figures-and-code.md). Built with GOOS=js GOARCH=wasm, it puts one object for each simulation on
// globalThis.chbSim and then calls globalThis.chbSimReady("P2"), if the page has defined it:
//
//	chbSim.oneByOne.curve(c0, m0, k0, k1, end, count)            the vitamin C clock from the rate equations
//	chbSim.oneByOne.formula(c0, m0, k0)                          the switching time c0/(k0 m0^2)
//	chbSim.oneByOne.switch(c0, m0, k0, k1)                       the switching time of the curve
//	chbSim.oneByOne.box(c0, m0, k0, k1, n, seed, run, end, count)  one box with n molecules of vitamin C
//	chbSim.oneByOne.boxSwitch(c0, m0, k0, k1, n, seed, run)      the switching time of that box
//
// The concentrations are in mmol/L, the constants in L/(mmol s) and the times in s. curve and box give a Float64Array
// with three numbers (iodide, iodine, vitamin C) for each of count times from 0 to end: concentrations from curve,
// and whole numbers of molecules from box. The others give a number. A call with bad arguments gives null. The
// functions run the model of sims/P2/one-by-one/model, the code that the tests of that package check, and web_test.go
// checks the bundle in Node against the same model run natively.
//
// The bundle uses no fmt and no encoding/json, so that it stays small.
package main

import (
	"errors"

	clock "github.com/tamnd/chemistry3-handbook/sims/P2/one-by-one/model"
)

// The most times, and the most molecules of vitamin C, that one call may take, so that a page does not stop for long.
const (
	mostTimes     = 5000
	mostMolecules = 5000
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
