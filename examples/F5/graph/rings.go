package graph

// region walk
// walk marks this atom, and then goes to each neighbour that has no mark yet.
func walk(near [][]int, atom int, seen []bool) {
	seen[atom] = true
	for _, next := range near[atom] {
		if !seen[next] {
			walk(near, next, seen)
		}
	}
}

// endregion

// region pieces
// Pieces counts how often a walk must start until each atom has a mark.
func Pieces(m Molecule) int {
	near := Neighbours(m)
	seen := make([]bool, len(m.Atoms))
	pieces := 0
	for atom := range m.Atoms {
		if !seen[atom] {
			pieces++
			walk(near, atom, seen)
		}
	}
	return pieces
}

// endregion

// region rings
// Rings counts the bonds that are left over when each piece is held together.
func Rings(m Molecule) int {
	return len(m.Bonds) - len(m.Atoms) + Pieces(m)
}

// InRing says for each bond whether it is in a ring: without it no new piece appears.
func InRing(m Molecule) []bool {
	in := make([]bool, len(m.Bonds))
	for i := range m.Bonds {
		less := Molecule{Atoms: m.Atoms}
		less.Bonds = append(less.Bonds, m.Bonds[:i]...)
		less.Bonds = append(less.Bonds, m.Bonds[i+1:]...)
		in[i] = Pieces(less) == Pieces(m)
	}
	return in
}

// endregion
