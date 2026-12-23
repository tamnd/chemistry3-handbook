package network

import (
	"fmt"
	"math"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
)

// Open reads the list of steps in a file.
func Open(path string) (Network, error) {
	text, err := os.ReadFile(path)
	if err != nil {
		return Network{}, err
	}
	n, err := Read(strings.Split(string(text), "\n"))
	if err != nil {
		return Network{}, fmt.Errorf("%s: %w", path, err)
	}
	return n, nil
}

// region high
// High says how high the sun stands at an hour of the first of July,
// at 45 degrees north: 1 is overhead, 0 is the horizon, and below 0 it is night.
func High(hour float64) float64 {
	place, season := 45*math.Pi/180, 23.1*math.Pi/180
	turn := 2 * math.Pi * hour / 24
	long := math.Sin(place) * math.Sin(season) // makes the day longer than the night
	return long - math.Cos(place)*math.Cos(season)*math.Cos(turn)
}

// endregion

// piece is the time in which we hold the sun still, in seconds.
const piece = 300

// region day
// Day follows the list from midnight, with a new height of the sun every five minutes.
// It gives the concentrations at each full hour. The first row is the start.
func (n Network) Day(c []float64, hours int, tol Tolerance) ([][]float64, Work, error) {
	rows := [][]float64{c}
	work := Work{}
	for k := 0; k < hours*3600/piece; k++ {
		middle := (float64(k) + 0.5) * piece / 3600 // the hour in the middle of the piece
		next, err := n.Light(High(middle)).Go(c, piece, tol, &work)
		if err != nil {
			return nil, work, fmt.Errorf("at %.1f h: %w", middle, err)
		}
		c = next
		if (k+1)%(3600/piece) == 0 {
			rows = append(rows, c)
		}
	}
	return rows, work, nil
}

// endregion

// region atoms
// Atoms counts the atoms that step j makes out of nothing (more than zero)
// or loses (less than zero).
// A balanced step gives an empty map.
func (n Network) Atoms(j int) (map[string]float64, error) {
	sum := map[string]float64{}
	for i, change := range n.Change[j] {
		if change == 0 {
			continue
		}
		name := strings.TrimRight(n.Names[i], "*") // O* is an O
		atoms, err := formula.Parse(name)
		if err != nil {
			return nil, fmt.Errorf("step %d, %s: %w", j+1, name, err)
		}
		for element, count := range atoms {
			sum[element] += change * float64(count)
			if sum[element] == 0 {
				delete(sum, element)
			}
		}
	}
	return sum, nil
}

// endregion

// Air gives the start of the day, in particles in a cubic centimetre, when all is the number of all particles there.
// The shares of the traces are those that Saunders and others took in 2003 for the clean air around their model.
// The share of water is our choice. All other substances of the list begin at zero.
func Air(all float64) map[string]float64 {
	traces := all * 1e-9 // one in a thousand million
	return map[string]float64{
		"N2": 0.78 * all, "O2": 0.21 * all, "H2O": 0.01 * all,
		"O3": 30 * traces, "CO": 100 * traces, "CH4": 1800 * traces, "H2": 500 * traces,
		"HCHO": 0.2 * traces, "NO2": 0.1 * traces,
	}
}
