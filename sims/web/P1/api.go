// Command P1 is the WebAssembly bundle of the simulations of P1 for the moving figures of the site
// (docs/plan/42-figures-and-code.md). Built with GOOS=js GOARCH=wasm, it puts one object for each simulation on
// globalThis.chbSim and then calls globalThis.chbSimReady("P1"), if the page has defined it:
//
//	chbSim.shells.rooms(z, electrons)                     for each orbital, from the inside out: n, l, the electrons in
//	                                                      it, the radius in pm that holds half of the cloud, the mean
//	                                                      charge that is left, and the mean work in eV against it on
//	                                                      the way out
//	chbSim.shells.left(z, electrons, room, end, places)   the charge that is left for an electron of an orbital, at
//	                                                      places from 0 to end pm
//	chbSim.shells.cloud(z, electrons, room, end, places)  the chance per pm to find the electron there
//
//	chbSim.stickyBalls.box(kelvin, room, seed)            argon atoms that push and pull in a cube, with room litres for a
//	                                                      mole: what the pushes add to pV/RT and what the pulls take away
//	                                                      in one short game, the edge of the cube in pm, and then x, y and
//	                                                      z of each atom in pm at the end of the game
//	chbSim.stickyBalls.pairs(room, from, to, places)      pV/RT from pairs alone, exact, at places from one temperature to
//	                                                      the other
//
// An orbital has its number in the list of rooms, from 0. The functions give a Float64Array, and a call with bad
// arguments gives null. They run the packages model of sims/P1/shells and sims/P1/sticky-balls, the code that the tests there check, and web_test.go
// checks the bundle in Node against the same model run natively. An atom that was computed once is kept.
//
// The bundle uses no fmt and no encoding/json, so that it stays small.
package main

import (
	"errors"

	shells "github.com/tamnd/chemistry3-handbook/sims/P1/shells/model"
)

// The most that one call may take, so that a page does not stop for long.
const mostPlaces = 2000

// The step of the grid in the page is twice that of the program, so that an atom takes half of the time.
const step = 2 * shells.Step

var errArgs = errors.New("bad arguments")

var kept = map[[2]int]*shells.Atom{}

func atom(z, electrons int) (*shells.Atom, error) {
	if a := kept[[2]int{z, electrons}]; a != nil {
		return a, nil
	}
	a, err := shells.SolveOn(z, electrons, true, step)
	if err == nil {
		kept[[2]int{z, electrons}] = a
	}
	return a, err
}

func shellsRooms(z, electrons int) ([]float64, error) {
	a, err := atom(z, electrons)
	if err != nil {
		return nil, err
	}
	var out []float64
	for i, r := range a.Rooms {
		out = append(out, float64(r.N), float64(r.L), float64(r.Count), a.Half(i)*shells.Bohr, a.Mean(i), a.Climb(i)*shells.Hartree)
	}
	return out, nil
}

// along gives f at places from 0 to end pm, where f takes a room and a distance in a0.
func along(z, electrons, room int, end float64, places int, f func(a *shells.Atom, r float64) float64) ([]float64, error) {
	if places < 2 || places > mostPlaces || !(end > 0 && end <= 2000) || room < 0 {
		return nil, errArgs
	}
	a, err := atom(z, electrons)
	if err != nil {
		return nil, err
	}
	if room >= len(a.Rooms) {
		return nil, errArgs
	}
	out := make([]float64, places)
	for i := range out {
		out[i] = f(a, end*float64(i)/float64(places-1)/shells.Bohr)
	}
	return out, nil
}

func shellsLeft(z, electrons, room int, end float64, places int) ([]float64, error) {
	return along(z, electrons, room, end, places, func(a *shells.Atom, r float64) float64 { return a.Left(room, r) })
}

func shellsCloud(z, electrons, room int, end float64, places int) ([]float64, error) {
	return along(z, electrons, room, end, places, func(a *shells.Atom, r float64) float64 {
		return a.Cloud(room, r) / shells.Bohr
	})
}
