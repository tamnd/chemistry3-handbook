// Package formula reads the formula of a substance, counts its atoms and gives its molar mass.
//
// It reads symbols, numbers, round brackets and the dot of a hydrate: H2O, Ca(OH)2, CuSO4·5H2O.
// It does not read charges, square brackets or small figures such as ₂, and it says so when it meets one.
package formula

import "fmt"

// tooMany is where the counting stops. No formula of a substance has so many atoms.
const tooMany = 1_000_000_000_000

// region add
// add puts the atoms of one list into another one, n times.
func add(into, from map[string]int, n int) {
	for name, count := range from {
		into[name] = min(into[name]+n*count, tooMany)
	}
}

// endregion

// region group
// group reads from place i to the next dot or to the end.
// It gives the atoms and the next place.
func group(signs []rune, i int) (map[string]int, int) {
	pile := []map[string]int{{}} // one list, and it is empty
	for i < len(signs) && !isDot(signs[i]) {
		top := pile[len(pile)-1]
		switch signs[i] {
		case '(': // a new list on the pile
			pile = append(pile, map[string]int{})
			i = i + 1
		case ')': // take the list off, n times into the one under it
			n, next := number(signs, i+1)
			pile = pile[:len(pile)-1]
			add(pile[len(pile)-1], top, n)
			i = next
		default: // a symbol and its number
			name, after := symbol(signs, i)
			n, next := number(signs, after)
			add(top, map[string]int{name: 1}, n)
			i = next
		}
	}
	return pile[0], i
}

// endregion

// region parse
// Parse reads a formula and gives how many atoms of each element it has.
func Parse(text string) (map[string]int, error) {
	signs := []rune(text)
	if err := fault(signs); err != nil {
		return nil, err
	}
	total := map[string]int{}
	i := 0
	for i < len(signs) {
		n, start := number(signs, i) // the 5 of 5H2O, or 1
		atoms, next := group(signs, start)
		add(total, atoms, n)
		i = next + 1 // over the dot
	}
	// endregion
	for name, count := range total {
		if count == tooMany {
			return nil, fmt.Errorf("%s counts to %d atoms or more, and this program stops there", name, tooMany)
		}
	}
	return total, nil
}

// region mass
// Mass adds the masses of all atoms, in g/mol. It goes through the elements in the order
// of the periodic table, so that the same atoms always give the same sum.
func Mass(atoms map[string]int) (float64, error) {
	for name := range atoms {
		if !isElement(name) {
			return 0, fmt.Errorf("%q is no element", name)
		}
	}
	mass := 0.0
	for _, name := range Symbols {
		n := atoms[name]
		if n > 0 && weight[name] == 0 { // technetium, for example: all its atoms decay
			return 0, fmt.Errorf("%s has no standard atomic weight", name)
		}
		mass = mass + float64(n)*weight[name]
	}
	return mass, nil
}

// endregion
