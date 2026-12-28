// Package water finds the lowest energy of one determinant for a water molecule, round by round, from a file of integrals.
package water

import (
	"encoding/csv"
	"fmt"
	"math"
	"os"
	"path/filepath"
	"strconv"
)

// Matrix is a table with rows and columns of the same number.
type Matrix [][]float64

// Molecule is what the program knows of water: two electrons for each pair, the push of the nuclei, and the integrals over the functions.
type Molecule struct {
	Pairs     int     // pairs of electrons
	Repulsion float64 // push of the nuclei, in hartree
	Overlap   Matrix
	One       Matrix    // motion and pull of the nuclei, in hartree
	push      []float64 // the different pushes (ab|cd), in hartree
}

// Read takes the integrals from the two files in the folder dir.
func Read(dir string) (*Molecule, error) {
	one, err := rows(filepath.Join(dir, "one-electron.csv"), 5)
	if err != nil {
		return nil, err
	}
	two, err := rows(filepath.Join(dir, "two-electron.csv"), 5)
	if err != nil {
		return nil, err
	}
	n := int(one[len(one)-1][0])
	m := &Molecule{Pairs: 5, Repulsion: 8.0023670618, Overlap: square(n), One: square(n), push: make([]float64, len(two))}
	if len(one) != n*(n+1)/2 || len(two) != place(n-1, n-1, n-1, n-1)+1 {
		return nil, fmt.Errorf("%s: %d functions do not fit %d and %d integrals", dir, n, len(one), len(two))
	}
	for _, r := range one {
		a, b := int(r[0])-1, int(r[1])-1
		m.Overlap[a][b], m.Overlap[b][a] = r[2], r[2]
		m.One[a][b], m.One[b][a] = r[3]+r[4], r[3]+r[4]
	}
	for _, r := range two {
		m.push[place(int(r[0])-1, int(r[1])-1, int(r[2])-1, int(r[3])-1)] = r[4]
	}
	return m, nil
}

// rows reads a table of numbers with one line of names.
func rows(path string, width int) ([][]float64, error) {
	f, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer f.Close()
	r := csv.NewReader(f)
	r.FieldsPerRecord = width
	text, err := r.ReadAll()
	if err != nil {
		return nil, err
	}
	if len(text) < 2 {
		return nil, fmt.Errorf("%s: no numbers", path)
	}
	out := make([][]float64, len(text)-1)
	for i, line := range text[1:] {
		out[i] = make([]float64, width)
		for j, s := range line {
			if out[i][j], err = strconv.ParseFloat(s, 64); err != nil {
				return nil, fmt.Errorf("%s, line %d: %q is no number", path, i+2, s)
			}
		}
	}
	return out, nil
}

func square(n int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]float64, n)
	}
	return m
}

// pair gives the place of the pair (a, b) in a list where (a, b) and (b, a) stand once.
func pair(a, b int) int {
	if a < b {
		a, b = b, a
	}
	return a*(a+1)/2 + b
}

func place(a, b, c, d int) int { return pair(pair(a, b), pair(c, d)) }

// Push is the integral (ab|cd) in hartree. Each different integral is kept once.
func (m *Molecule) Push(a, b, c, d int) float64 { return m.push[place(a, b, c, d)] }

// region matrix

// Fock makes the matrix of one electron in the cloud of all of them.
func (m *Molecule) Fock(cloud Matrix) Matrix {
	n := len(cloud)
	f := square(n)
	for a := 0; a < n; a++ {
		for b := 0; b < n; b++ {
			f[a][b] = m.One[a][b]
			for c := 0; c < n; c++ {
				for d := 0; d < n; d++ {
					f[a][b] += cloud[c][d] * (m.Push(a, b, c, d) - m.Push(a, c, b, d)/2)
				}
			}
		}
	}
	return f
}

// endregion

// region round

// Round goes once around: from a matrix to orbitals, to a cloud, to its energy
// and to the next matrix.
func (m *Molecule) Round(f Matrix) (float64, Matrix) {
	_, orbitals := Levels(f, m.Overlap)
	cloud := Cloud(orbitals, m.Pairs)
	next := m.Fock(cloud)
	energy := m.Repulsion
	for a := range cloud {
		for b := range cloud {
			energy += cloud[a][b] * (m.One[a][b] + next[a][b]) / 2
		}
	}
	return energy, next
}

// endregion

// region loop

// Settle goes around until two energies differ by less than stop. It gives
// the energy of the start (round 0) and after each round, and the last matrix.
func (m *Molecule) Settle(stop float64, most int) ([]float64, Matrix, error) {
	energy, f := m.Round(m.One) // at the start no electron feels another one
	energies := []float64{energy}
	for round := 1; round <= most; round++ {
		energy, f = m.Round(f)
		energies = append(energies, energy)
		if math.Abs(energy-energies[round-1]) < stop {
			return energies, f, nil
		}
	}
	return energies, f, fmt.Errorf("not at rest after %d rounds", most)
}

// endregion

// Cloud is the density matrix of pairs of electrons in the lowest orbitals.
func Cloud(orbitals Matrix, pairs int) Matrix {
	p := square(len(orbitals))
	for a := range p {
		for b := range p {
			for i := 0; i < pairs; i++ {
				p[a][b] += 2 * orbitals[a][i] * orbitals[b][i]
			}
		}
	}
	return p
}
