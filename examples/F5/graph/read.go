package graph

// nobody stands for an atom that is not there.
const nobody = -1

// region hand
// hand is what the program holds while it reads.
type hand struct {
	last    int          // the atom at which we stand
	order   int          // the bond that comes next: 1, 2 or 3
	pile    []int        // the atoms at which a bracket was opened
	waiting map[rune]end // the ring numbers that wait for their partner
}

// end is one end of a bond whose other end is still to come.
type end struct {
	atom, order int
}

// endregion

// region read
// Read goes through a line of SMILES once, from left to right.
func Read(smiles string) (Molecule, error) {
	signs := []rune(smiles)
	if err := fault(signs); err != nil {
		return Molecule{}, err
	}
	m := Molecule{}
	now := hand{last: nobody, order: 1, waiting: map[rune]end{}}
	i := 0
	for i < len(signs) {
		i = step(&m, &now, signs, i)
	}
	if err := fill(&m); err != nil {
		return Molecule{}, err
	}
	return m, nil
}

// endregion

// region step
// step reads what stands at place i and gives the next place.
func step(m *Molecule, now *hand, signs []rune, i int) int {
	switch signs[i] {
	case '(': // this atom waits on the pile
		now.pile = append(now.pile, now.last)
	case ')': // back to the atom that waited
		now.last = now.pile[len(now.pile)-1]
		now.pile = now.pile[:len(now.pile)-1]
	case '=':
		now.order = 2
	case '#':
		now.order = 3
	case '.': // a new piece begins, with no bond
		now.last = nobody
	case '1', '2', '3', '4', '5', '6', '7', '8', '9':
		closeRing(m, now, signs[i])
	default:
		return addAtom(m, now, signs, i)
	}
	return i + 1
}

// endregion

// region atom
// addAtom reads one atom, joins it to the last one, and gives the next place.
func addAtom(m *Molecule, now *hand, signs []rune, i int) int {
	name, flat, next := symbol(signs, i)
	m.Atoms = append(m.Atoms, Atom{Name: name, Flat: flat, Place: i + 1})
	newest := len(m.Atoms) - 1
	if now.last != nobody {
		join(m, now.last, newest, now.order)
	}
	now.last = newest
	now.order = 1
	return next
}

// endregion

// region ring
// closeRing meets a ring number. The first one waits, and the second one makes a bond.
func closeRing(m *Molecule, now *hand, number rune) {
	first, waits := now.waiting[number]
	if waits {
		join(m, first.atom, now.last, max(first.order, now.order))
		delete(now.waiting, number)
	} else {
		now.waiting[number] = end{atom: now.last, order: now.order}
	}
	now.order = 1
}

// endregion

// symbol reads the letters of the atom at place i: its name, whether the letter is small, and the next place.
// Where no atom of this reader stands, the name is empty.
func symbol(signs []rune, i int) (string, bool, int) {
	switch r := signs[i]; r {
	case 'C', 'B':
		if i+1 < len(signs) && string(signs[i:i+2]) == "Cl" {
			return "Cl", false, i + 2
		}
		if i+1 < len(signs) && string(signs[i:i+2]) == "Br" {
			return "Br", false, i + 2
		}
		if r == 'C' {
			return "C", false, i + 1
		}
	case 'N', 'O', 'S', 'P', 'F', 'I':
		return string(r), false, i + 1
	case 'c', 'n', 'o', 's':
		return string(r - 'a' + 'A'), true, i + 1
	}
	return "", false, i + 1
}
