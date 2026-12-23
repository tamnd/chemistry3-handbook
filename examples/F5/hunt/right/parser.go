// Package right is the parser of Chapter 1 in one short file. The copies a to h beside it have one mistake each.
package right

import (
	"fmt"

	"github.com/tamnd/chemistry3-handbook/examples/F5/formula"
)

func isSmall(r rune) bool { return 'a' <= r && r <= 'z' }
func isDigit(r rune) bool { return '0' <= r && r <= '9' }
func isDot(r rune) bool   { return r == '·' || r == '*' }

func isElement(name string) bool {
	for _, known := range formula.Symbols {
		if name == known {
			return true
		}
	}
	return false
}

// region symbol
// symbol reads the symbol that begins at place i, and gives it with the next place.
func symbol(signs []rune, i int) (string, int) {
	next := i + 1
	if next < len(signs) && isSmall(signs[next]) {
		next = next + 1
	}
	return string(signs[i:next]), next
}

// endregion

// region number
// number reads the digits that begin at place i. Where no digit stands, the number is 1.
func number(signs []rune, i int) (int, int) {
	if i == len(signs) || !isDigit(signs[i]) {
		return 1, i
	}
	n := 0
	for i < len(signs) && isDigit(signs[i]) {
		n = 10*n + int(signs[i]-'0')
		i = i + 1
	}
	return n, i
}

// endregion

// add puts the atoms of one list into another one, n times.
func add(into, from map[string]int, n int) {
	for name, count := range from {
		into[name] = into[name] + n*count
	}
}

// region group
// group reads from place i to the next dot or to the end.
func group(signs []rune, i int) (map[string]int, int, error) {
	pile := []map[string]int{{}}
	for i < len(signs) && !isDot(signs[i]) {
		top := pile[len(pile)-1]
		switch {
		case signs[i] == '(':
			pile = append(pile, map[string]int{})
			i = i + 1
		case signs[i] == ')' && len(pile) > 1:
			n, next := number(signs, i+1)
			pile = pile[:len(pile)-1]
			add(pile[len(pile)-1], top, n)
			i = next
		default:
			name, after := symbol(signs, i)
			if !isElement(name) {
				return nil, i, fmt.Errorf("position %d: found %q, which is no element", i+1, name)
			}
			n, next := number(signs, after)
			top[name] = top[name] + n
			i = next
		}
	}
	if len(pile) > 1 {
		return nil, i, fmt.Errorf("position %d: the formula ends, and a bracket is still open", i)
	}
	return pile[0], i, nil
}

// endregion

// region parse
// Parse reads a formula and gives how many atoms of each element it has.
func Parse(text string) (map[string]int, error) {
	signs := []rune(text)
	if len(signs) == 0 {
		return nil, fmt.Errorf("the formula is empty")
	}
	total := map[string]int{}
	i := 0
	for i < len(signs) {
		n, start := number(signs, i)
		atoms, next, err := group(signs, start)
		if err != nil {
			return nil, err
		}
		add(total, atoms, n)
		i = next + 1
	}
	return total, nil
}

// endregion
