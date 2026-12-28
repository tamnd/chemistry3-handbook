// Package sets counts the functions of a molecule in a named set and estimates where a ladder of sets ends.
package sets

import (
	"fmt"
	"strings"
)

// Kinds has the functions on one hydrogen atom and on one atom from boron to neon.
var Kinds = map[string][2]string{
	"STO-3G":    {"1s", "2s1p"},
	"6-31G":     {"2s", "3s2p"},
	"6-31G*":    {"2s", "3s2p1d"},
	"cc-pVDZ":   {"2s1p", "3s2p1d"},
	"def2-TZVP": {"3s1p", "5s3p2d1f"},
	"cc-pVTZ":   {"3s2p1d", "4s3p2d1f"},
	"cc-pVQZ":   {"4s3p2d1f", "5s4p3d2f1g"},
}

// region count

// Count adds up a list of kinds such as "3s2p1d".
// One s is 1 function, one p 3, one d 5, one f 7, one g 9.
func Count(kinds string) (int, error) {
	total := 0
	for i := 0; i+1 < len(kinds); i += 2 {
		many := int(kinds[i] - '0')
		kind := strings.IndexByte("spdfg", kinds[i+1])
		if many < 1 || many > 9 || kind < 0 {
			return 0, fmt.Errorf("cannot read %q", kinds[i:i+2])
		}
		total += many * (2*kind + 1)
	}
	return total, nil
}

// endregion

// Molecule counts the functions of a molecule with so many hydrogen atoms and so many atoms from boron to neon.
func Molecule(set string, hydrogen, heavy int) (int, error) {
	kinds, found := Kinds[set]
	if !found {
		return 0, fmt.Errorf("no set %q", set)
	}
	light, err := Count(kinds[0])
	if err != nil {
		return 0, err
	}
	large, err := Count(kinds[1])
	if err != nil {
		return 0, err
	}
	return hydrogen*light + heavy*large, nil
}

// region limit

// Limit is the end of the ladder from two rungs that follow each other,
// if the missing part falls as one over the cube of the rung.
func Limit(rung float64, lower float64, upper float64) float64 {
	a := rung * rung * rung
	b := (rung + 1) * (rung + 1) * (rung + 1)
	return (b*upper - a*lower) / (b - a)
}

// endregion
