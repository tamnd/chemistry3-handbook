package main

import sticky "github.com/tamnd/chemistry3-handbook/sims/P1/sticky-balls/model"

// The game in the page is short: the reader waits for it at each move of a slider.
const (
	stickyAtoms  = 108
	stickySettle = 200
	stickyRounds = 600
)

var argon = sticky.Valley{Depth: sticky.Depth, Bottom: sticky.Bottom}

func stickyBox(kelvin, room float64, seed int) ([]float64, error) {
	if seed < 0 {
		return nil, errArgs
	}
	b, err := sticky.New(stickyAtoms, room/argon.Cube(), argon.Heat(kelvin), uint64(seed), 0)
	if err != nil {
		return nil, err
	}
	b.Settle(stickySettle)
	r := b.Read(stickyRounds)
	out := []float64{r.Push, r.Pull, b.Side * argon.Bottom}
	for _, p := range b.Places {
		out = append(out, p[0]*argon.Bottom, p[1]*argon.Bottom, p[2]*argon.Bottom)
	}
	return out, nil
}

func stickyPairs(room, from, to float64, places int) ([]float64, error) {
	if places < 2 || places > 200 || !(room >= 0.01 && room <= 1000) || !(from >= 50 && from < to && to <= 10000) {
		return nil, errArgs
	}
	out := make([]float64, places)
	for i := range out {
		push, pull := sticky.Thin(argon.Heat(from + (to-from)*float64(i)/float64(places-1)))
		out[i] = 1 + (push-pull)*argon.Cube()/room
	}
	return out, nil
}
