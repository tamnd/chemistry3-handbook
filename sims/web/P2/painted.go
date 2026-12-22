package main

import painted "github.com/tamnd/chemistry3-handbook/sims/P2/painted-ions/model"

const (
	mostIons    = 2000
	mostMinutes = 2000
)

func paintedGame(water, layer, swap, seed, minutes int) (*painted.Game, error) {
	if water > mostIons || layer > mostIons || minutes < 0 || minutes > mostMinutes || seed < 0 {
		return nil, errArgs
	}
	return painted.New(painted.Border{Water: water, Layer: layer, Painted: water, Swap: swap}, uint64(seed), 0)
}

// paintedTrace gives for each minute from 0 to minutes the painted ions in the water and what the law expects.
func paintedTrace(water, layer, swap, seed, minutes int) ([]float64, error) {
	g, err := paintedGame(water, layer, swap, seed, minutes)
	if err != nil {
		return nil, err
	}
	law, err := g.Law(minutes)
	if err != nil {
		return nil, err
	}
	out := make([]float64, 0, 2*(minutes+1))
	for {
		out = append(out, float64(g.Wet()), law[g.Minute].Mean)
		if g.Minute == minutes {
			return out, nil
		}
		g.Step()
	}
}

// paintedPlaces gives a number for each place after the minutes, first in the water and then in the layer: 1 for a painted
// ion, plus 2 for one that has never been out of the water, plus 4 for one that came in the last minute.
func paintedPlaces(water, layer, swap, seed, minutes int) ([]float64, error) {
	g, err := paintedGame(water, layer, swap, seed, minutes)
	if err != nil {
		return nil, err
	}
	for g.Minute < minutes {
		g.Step()
	}
	out := make([]float64, len(g.Side))
	for i := range out {
		if g.IsPainted(i) {
			out[i]++
		}
		if g.HasStayed(i) {
			out[i] += 2
		}
		if g.Fresh[i] {
			out[i] += 4
		}
	}
	return out, nil
}
