package graph

import "fmt"

// fault goes through the line once and gives the first fault as an error. A place counts from 1.
func fault(signs []rune) error {
	if len(signs) == 0 {
		return fmt.Errorf("the line is empty; write one like CCO")
	}
	opened := []int{}             // the places of the brackets that are still open
	waiting := map[rune]int{}     // the places of the ring numbers without a partner
	bond := 0                     // the place of a bond sign that waits for an atom, or 0
	whole, behind := false, false // an atom or a branch is complete; the atom stands directly before
	i := 0
	for i < len(signs) {
		place, sign := i+1, signs[i]
		switch {
		case sign == '=' || sign == '#':
			if behindBracket := i > 0 && signs[i-1] == '('; !whole && !behindBracket {
				return fmt.Errorf("position %d: found %q, but no atom stands before it", place, string(sign))
			}
			bond, whole = place, false
		case '1' <= sign && sign <= '9':
			if !behind {
				return fmt.Errorf("position %d: found the ring number %c; it stands directly behind its atom", place, sign)
			}
			if waiting[sign] > 0 {
				delete(waiting, sign)
			} else {
				waiting[sign] = place
			}
			bond, whole = 0, true
		case bond > 0 && (sign == '(' || sign == ')' || sign == '.'):
			return fmt.Errorf("position %d: found %q; an atom or a ring number must follow the bond sign", place, string(sign))
		case sign == '(':
			if !whole {
				return fmt.Errorf("position %d: found %q, but no atom stands before it", place, "(")
			}
			opened = append(opened, place)
			whole, behind = false, false
		case sign == ')':
			if len(opened) == 0 {
				return fmt.Errorf("position %d: found %q, but no bracket is open", place, ")")
			}
			if !whole {
				return fmt.Errorf("position %d: found %q, but nothing stands in this bracket", place, ")")
			}
			opened = opened[:len(opened)-1]
			behind = false
		case sign == '.':
			if !whole || len(opened) > 0 {
				return fmt.Errorf("position %d: found %q; a dot stands between two pieces, outside of all brackets", place, ".")
			}
			whole, behind = false, false
		default:
			name, _, next := symbol(signs, i)
			if name == "" {
				return fmt.Errorf("position %d: found %q; %s", place, string(sign), why(signs, i))
			}
			bond, whole, behind = 0, true, true
			i = next - 1
		}
		i++
	}
	switch first := earliest(waiting); {
	case bond > 0:
		return fmt.Errorf("position %d: the line ends behind this bond sign, and an atom must follow it", bond)
	case len(opened) > 0:
		return fmt.Errorf("position %d: this bracket is never closed", opened[len(opened)-1])
	case first > 0:
		return fmt.Errorf("position %d: the ring number %c waits here for a second %c, and none comes",
			first, signs[first-1], signs[first-1])
	case !whole:
		return fmt.Errorf("position %d: the line ends here, but a piece must follow the dot", len(signs))
	}
	return nil
}

// earliest gives the smallest place in the list of the ring numbers that wait, or 0.
func earliest(waiting map[rune]int) int {
	first := 0
	for _, place := range waiting {
		if first == 0 || place < first {
			first = place
		}
	}
	return first
}

// why says what this reader expected where it found a sign that it does not know.
func why(signs []rune, i int) string {
	switch sign := signs[i]; sign {
	case '[', ']':
		return "this reader has no square brackets, so it reads no charges and no hands"
	case '+', '@', '/', '\\':
		return "this reader has no charges and no hands"
	case '-', ':':
		return "a single bond and a bond of a flat ring have no sign here"
	case '0', '%':
		return "this reader has the ring numbers 1 to 9"
	case 'H':
		return "a hydrogen is not written; the program fills it in"
	}
	return "it is no letter and no sign that this reader knows"
}

// twice looks for a bond from an atom to itself and for two bonds between the same two atoms.
func twice(m *Molecule) error {
	seen := map[[2]int]bool{}
	for _, bond := range m.Bonds {
		pair := [2]int{min(bond.A, bond.B), max(bond.A, bond.B)}
		if bond.A == bond.B {
			return fmt.Errorf("position %d: this atom would be joined to itself", m.Atoms[bond.A].Place)
		}
		if seen[pair] {
			return fmt.Errorf("positions %d and %d: these two atoms are joined twice; a double bond has the sign =",
				m.Atoms[pair[0]].Place, m.Atoms[pair[1]].Place)
		}
		seen[pair] = true
	}
	return nil
}
