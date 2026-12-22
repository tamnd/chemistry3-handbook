// Package model computes the mass spectrum of a molecule from its formula and the isotopes of its elements. It has no
// fmt, so that a WebAssembly bundle can use it.
package model

import (
	"errors"
	"math"
	"slices"
)

// MaxAtoms is the largest number of atoms of one element in a formula.
const MaxAtoms = 1000

// Parse reads a formula such as CHCl3 or Ca(OH)2 and gives the number of atoms of each element.
func Parse(formula string) (map[string]int, error) {
	bad := errors.New("this is not a formula: " + formula)
	i := 0
	number := func() (int, bool) {
		start, n := i, 0
		for i < len(formula) && formula[i] >= '0' && formula[i] <= '9' {
			n = min(10*n+int(formula[i]-'0'), MaxAtoms+1)
			i++
		}
		if start == i {
			return 1, true
		}
		return n, n > 0 && formula[start] != '0'
	}
	var group func(depth int) (map[string]int, bool)
	group = func(depth int) (map[string]int, bool) {
		all := map[string]int{}
		for i < len(formula) {
			part := map[string]int{}
			switch c := formula[i]; {
			case c == '(':
				i++
				inside, ok := group(depth + 1)
				if !ok || len(inside) == 0 || i >= len(formula) {
					return nil, false
				}
				i++ // the closing bracket
				part = inside
			case c == ')':
				return all, depth > 0
			case c >= 'A' && c <= 'Z':
				start := i
				i++
				for i < len(formula) && formula[i] >= 'a' && formula[i] <= 'z' {
					i++
				}
				part[formula[start:i]] = 1
			default:
				return nil, false
			}
			n, ok := number()
			if !ok {
				return nil, false
			}
			for e, k := range part {
				all[e] += k * n
				if all[e] > MaxAtoms {
					return nil, false
				}
			}
		}
		return all, depth == 0
	}
	atoms, ok := group(0)
	if !ok || len(atoms) == 0 {
		return nil, bad
	}
	return atoms, nil
}

// Peak is all the molecules with one mass number.
type Peak struct {
	A     int     // the sum of the mass numbers
	Share float64 // the part of all molecules
	Mass  float64 // the mean mass of these molecules, u
}

// join lets each molecule of a meet each one of b. The chances multiply and the masses add.
func join(a, b []Peak) []Peak {
	low := a[0].A + b[0].A
	out := make([]Peak, a[len(a)-1].A+b[len(b)-1].A-low+1)
	for i := range out {
		out[i].A = low + i
	}
	for _, x := range a {
		for _, y := range b {
			p := &out[x.A+y.A-low]
			w := x.Share * y.Share
			p.Share += w
			p.Mass += float64(w * (x.Mass + y.Mass)) // a sum for now
		}
	}
	for i := range out {
		if out[i].Share > 0 {
			out[i].Mass /= out[i].Share
		}
	}
	return out
}

// Pattern gives the peaks of a molecule in the order of the mass, each mass number with a chance above zero. The shares
// of the isotopes of an element may add up to a little more or less than 1; Pattern divides by their sum.
func Pattern(atoms map[string]int, isotopes map[string][]Isotope) ([]Peak, error) {
	all := []Peak{{Share: 1}}
	var names []string
	for e := range atoms {
		names = append(names, e)
	}
	slices.Sort(names) // the same order each time, so that the last digit is the same
	for _, e := range names {
		list := slices.Clone(isotopes[e])
		if len(list) == 0 {
			return nil, errors.New("the table has no isotopes of the element " + e)
		}
		slices.SortFunc(list, func(a, b Isotope) int { return a.A - b.A })
		sum := 0.0
		for _, s := range list {
			if !(s.Share >= 0) || math.IsInf(s.Share, 0) || s.A < 1 || !(s.Mass > 0) {
				return nil, errors.New("a share below zero, or an isotope with no mass, in the element " + e)
			}
			sum += s.Share
		}
		if !(sum > 0) {
			return nil, errors.New("the shares of the element " + e + " add up to zero")
		}
		one := make([]Peak, list[len(list)-1].A-list[0].A+1)
		for i := range one {
			one[i].A = list[0].A + i
		}
		for _, s := range list {
			one[s.A-list[0].A] = Peak{s.A, s.Share / sum, s.Mass}
		}
		// n atoms by doubling: 1, 2, 4, 8 and so on, and those that n needs.
		for n := atoms[e]; ; {
			if n&1 == 1 {
				all = join(all, one)
			}
			if n >>= 1; n == 0 {
				break
			}
			one = join(one, one)
		}
	}
	return slices.DeleteFunc(all, func(p Peak) bool { return p.Share == 0 }), nil
}

// Mean is the mean mass of the molecules, which is the molar mass in g/mol as a number.
func Mean(peaks []Peak) float64 {
	m := 0.0
	for _, p := range peaks {
		m += float64(p.Share * p.Mass)
	}
	return m
}
