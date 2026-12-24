package graph

import (
	"fmt"
	"strconv"
)

// tooMany is the message for an atom with more bonds than its element can have here.
const tooMany = "position %d: this %s has %d bonds, more than %s has in most molecules"

// region usual
// usual has the numbers of bonds that an atom without a charge has in most molecules.
var usual = map[string][]int{
	"C": {4}, "N": {3}, "O": {2}, "S": {2, 4, 6}, "P": {3, 5},
	"F": {1}, "Cl": {1}, "Br": {1}, "I": {1},
}

// missing gives how many hydrogens an atom takes that has so many bonds already.
func missing(atom Atom, bonds int) (int, error) {
	for _, n := range usual[atom.Name] {
		if atom.Flat && n > bonds {
			return n - bonds - 1, nil // one more for its part in the flat ring
		}
		if n >= bonds {
			return n - bonds, nil
		}
	}
	return 0, fmt.Errorf(tooMany, atom.Place, atom.Name, bonds, atom.Name)
}

// endregion

// region fill
// fill gives each atom its hydrogens. It works on the molecule itself.
func fill(m *Molecule) error {
	if err := twice(m); err != nil {
		return err
	}
	bonds := make([]int, len(m.Atoms))
	for _, bond := range m.Bonds {
		bonds[bond.A] = bonds[bond.A] + bond.Order
		bonds[bond.B] = bonds[bond.B] + bond.Order
	}
	for i, atom := range m.Atoms {
		n, err := missing(atom, bonds[i])
		if err != nil {
			return err
		}
		m.Atoms[i].Hydrogens = n
	}
	return nil
}

// endregion

// region formula
// Formula writes the formula: carbon, hydrogen, and the others by the alphabet.
func Formula(m Molecule) string {
	count := map[string]int{}
	for _, atom := range m.Atoms {
		count[atom.Name]++
		count["H"] = count["H"] + atom.Hydrogens
	}
	text := ""
	for _, name := range []string{"C", "H", "Br", "Cl", "F", "I", "N", "O", "P", "S"} {
		if count[name] > 0 {
			text = text + name
		}
		if count[name] > 1 {
			text = text + strconv.Itoa(count[name])
		}
	}
	return text
}

// endregion
