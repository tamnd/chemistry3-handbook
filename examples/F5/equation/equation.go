// Package equation counts the atoms on one side of an equation.
package equation

import "github.com/tamnd/chemistry3-handbook/examples/F5/formula"

// region atoms
// Part is one substance of an equation, with the number that stands before it.
type Part struct {
	N    int
	Text string
}

// Atoms counts the atoms of all parts of one side.
func Atoms(parts []Part) (map[string]int, error) {
	total := map[string]int{}
	for _, part := range parts {
		atoms, err := formula.Parse(part.Text)
		if err != nil {
			return nil, err
		}
		for name, count := range atoms {
			total[name] = total[name] + part.N*count
		}
	}
	return total, nil
}

// endregion
