// Command F3 is the WebAssembly bundle of the simulations of F3 for the moving figures of the site
// (docs/plan/42-figures-and-code.md). Built with GOOS=js GOARCH=wasm, it puts one object for each simulation on
// globalThis.chbSim and then calls globalThis.chbSimReady("F3"), if the page has defined it:
//
//	chbSim.spreadOfS.samples(n, count, seed)   for each of count samples: s, the mean and then the n readings
//	chbSim.spreadOfS.law(n, end, count)        the height of the exact law of s at count places from 0 to end
//	chbSim.spreadOfS.below(n, s)               the exact part of the samples with a standard deviation below s
//
// The true standard deviation is 1. samples and law give a Float64Array, below a number, and a call with bad arguments
// gives null. The functions run sims/F3/spread-of-s/model, the code that the tests of that package check, and web_test.go
// checks the bundle in Node against the same model run natively.
//
// The bundle uses no fmt and no encoding/json, so that it stays small.
package main

import (
	"errors"

	spread "github.com/tamnd/chemistry3-handbook/sims/F3/spread-of-s/model"
)

// The most that one call may take, so that a page does not stop for long.
const (
	mostSamples = 2000
	mostPlaces  = 2000
)

var errArgs = errors.New("bad arguments")

func spreadSamples(n, count, seed int) ([]float64, error) {
	if count > mostSamples || seed < 0 {
		return nil, errArgs
	}
	xs, err := spread.Draw(n, count, uint64(seed))
	if err != nil {
		return nil, err
	}
	out := make([]float64, 0, count*(n+2))
	for _, x := range xs {
		out = append(append(out, x.S, x.Mean), x.Readings...)
	}
	return out, nil
}

func spreadLaw(n int, end float64, count int) ([]float64, error) {
	if n < 2 || n > spread.MostReadings || count < 2 || count > mostPlaces || !(end > 0 && end < 100) {
		return nil, errArgs
	}
	out := make([]float64, count)
	for i := range out {
		out[i] = spread.Law{N: n}.Density(end * float64(i) / float64(count-1))
	}
	return out, nil
}

func spreadBelow(n int, s float64) (float64, error) {
	if n < 2 || n > spread.MostReadings || !(s >= 0 && s < 100) {
		return 0, errArgs
	}
	return spread.Law{N: n}.Below(s), nil
}
