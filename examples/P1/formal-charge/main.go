// The two counts of Chapter 10 of P1 for a Lewis structure: the formal charges and the electrons round each atom.
//
//	go run ./P1/formal-charge O:4 C:0 O:4 1=2 2=3
//	go run ./P1/formal-charge -charge -1 S:4 C:0 N:4 1=2 2=3
//
// An atom is a symbol and the number of its lone electrons. A bond is the numbers of two atoms with -, = or # between them,
// for one, two or three lines. The program tells when the electrons do not fit the charge of the whole, and when an atom
// does not count eight, or two for hydrogen.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"strconv"
	"strings"
)

// outer has the number of outer electrons of the free atom.
var outer = map[string]int{
	"H": 1, "Be": 2, "B": 3, "C": 4, "N": 5, "O": 6, "F": 7, "Al": 3, "Si": 4, "P": 5, "S": 6, "Cl": 7, "Se": 6, "Br": 7, "I": 7, "Xe": 8,
}

type bond struct{ a, b, lines int }

// region charges
// charges gives the formal charge of each atom and the electrons that
// it counts as its own when both partners count a shared pair.
func charges(atoms []string, lone []int, bonds []bond) (q, count []int) {
	for i, a := range atoms {
		q = append(q, outer[a]-lone[i])
		count = append(count, lone[i])
	}
	for _, b := range bonds {
		for _, i := range []int{b.a, b.b} {
			q[i] -= b.lines         // one electron of each pair
			count[i] += 2 * b.lines // both electrons of each pair
		}
	}
	return q, count
}

// endregion

// faults compares the two counts with what they should be.
func faults(atoms []string, q, count []int, charge int) (out []string) {
	sum := 0
	for i, a := range atoms {
		sum += q[i]
		full := 8
		if a == "H" {
			full = 2
		}
		if count[i] != full {
			out = append(out, fmt.Sprintf("atom %d, %s, counts %d electrons and not %d", i+1, a, count[i], full))
		}
	}
	if sum != charge {
		out = append(out, fmt.Sprintf("the charges add up to %+d and not to %+d, so the drawing has the wrong number of electrons: %+d", sum, charge, charge-sum))
	}
	return out
}

func read(args []string) (atoms []string, lone []int, bonds []bond, err error) {
	bad := func(s, why string) error { return fmt.Errorf("%q: %s", s, why) }
	for _, s := range args {
		if symbol, number, ok := strings.Cut(s, ":"); ok {
			n, err := strconv.Atoi(number)
			if err != nil || n < 0 || n > 8 {
				return nil, nil, nil, bad(s, "an atom has 0 to 8 lone electrons")
			}
			if _, ok := outer[symbol]; !ok {
				return nil, nil, nil, bad(s, "the program does not know this atom")
			}
			if len(bonds) > 0 {
				return nil, nil, nil, bad(s, "the atoms come before the bonds")
			}
			atoms, lone = append(atoms, symbol), append(lone, n)
			continue
		}
		at := strings.IndexAny(s, "-=#")
		if at < 0 {
			return nil, nil, nil, bad(s, "this is no atom, as O:4, and no bond, as 1=2")
		}
		a, errA := strconv.Atoi(s[:at])
		b, errB := strconv.Atoi(s[at+1:])
		if errA != nil || errB != nil || a < 1 || b < 1 || a > len(atoms) || b > len(atoms) || a == b {
			return nil, nil, nil, bad(s, "a bond needs the numbers of two atoms of the list")
		}
		bonds = append(bonds, bond{a - 1, b - 1, 1 + strings.IndexByte("-=#", s[at])})
	}
	if len(atoms) == 0 {
		return nil, nil, nil, fmt.Errorf("give the atoms and the bonds, as O:4 C:0 O:4 1=2 2=3")
	}
	return atoms, lone, bonds, nil
}

func run(args []string, w io.Writer) error {
	f := flag.NewFlagSet("formal-charge", flag.ContinueOnError)
	f.SetOutput(io.Discard)
	charge := f.Int("charge", 0, "the charge of the whole")
	if err := f.Parse(args); err != nil {
		return err
	}
	atoms, lone, bonds, err := read(f.Args())
	if err != nil {
		return err
	}
	q, count := charges(atoms, lone, bonds)
	for i, a := range atoms {
		fmt.Fprintf(w, "%d %-2s  charge %+d  counts %d\n", i+1, a, q[i], count[i])
	}
	for _, s := range faults(atoms, q, count, *charge) {
		fmt.Fprintln(w, "look again:", s)
	}
	return nil
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "formal-charge:", err)
		os.Exit(2)
	}
}
