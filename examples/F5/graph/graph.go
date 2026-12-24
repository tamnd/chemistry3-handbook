// Package graph reads a molecule from a line of SMILES, fills in the hydrogens and counts the rings.
//
// It knows the letters C, N, O, S, P, F, Cl, Br and I, the small letters c, n, o and s, and the signs = # ( ) and the dot,
// with the ring numbers 1 to 9. It has no square brackets, so it reads no charges and no hands, and it says so when it meets one.
package graph

// region molecule
// Atom is one atom of a molecule.
type Atom struct {
	Name      string // the symbol of its element
	Flat      bool   // true when the line has a small letter for it
	Hydrogens int    // the hydrogens that nobody wrote
	Place     int    // where it stands in the line, counted from 1
}

// Bond joins the atoms number A and B. Order is 1, 2 or 3.
type Bond struct {
	A, B, Order int
}

// Molecule is two lists: the atoms, and the bonds between them.
type Molecule struct {
	Atoms []Atom
	Bonds []Bond
}

// endregion

// region join
// join writes a new bond into the molecule.
func join(m *Molecule, a, b, order int) {
	m.Bonds = append(m.Bonds, Bond{A: a, B: b, Order: order})
}

// endregion

// region neighbours
// Neighbours gives for each atom the numbers of the atoms that it is joined to.
func Neighbours(m Molecule) [][]int {
	near := make([][]int, len(m.Atoms)) // one empty list for each atom
	for _, bond := range m.Bonds {
		near[bond.A] = append(near[bond.A], bond.B)
		near[bond.B] = append(near[bond.B], bond.A)
	}
	return near
}

// endregion
