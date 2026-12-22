package main

import (
	"fmt"
	"math"
	"slices"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/chem/eq"
)

// System is what the flags ask for: the names of the substances in the order in which they come, and the reactions.
type System struct {
	Names []string
	Mix   eq.Mix
	Rs    []eq.Reaction
}

// phase reads the end of a name: (s), (l) and (aq). A name without one, or with (g), is a gas.
func phase(name string) eq.Phase {
	switch {
	case strings.HasSuffix(name, "(s)"), strings.HasSuffix(name, "(l)"):
		return eq.Pure
	case strings.HasSuffix(name, "(aq)"):
		return eq.Solute
	}
	return eq.Gas
}

func (s *System) index(name string) int {
	if i := slices.Index(s.Names, name); i >= 0 {
		return i
	}
	s.Names = append(s.Names, name)
	s.Mix.N = append(s.Mix.N, 0)
	s.Mix.Phase = append(s.Mix.Phase, phase(name))
	return len(s.Names) - 1
}

// read makes a system from equations such as "N2O4 = 2 NO2", their constants and the amounts such as "N2O4=1,NO2=0.5".
func read(equations []string, ks []float64, start string) (*System, error) {
	if len(equations) == 0 || len(equations) != len(ks) {
		return nil, fmt.Errorf("want one -k for each -r, and there are %d and %d", len(ks), len(equations))
	}
	s := &System{}
	parts := make([]map[int]float64, len(equations))
	for i, e := range equations {
		left, right, ok := strings.Cut(e, "=")
		if !ok {
			return nil, fmt.Errorf("%q: want an equation such as N2O4 = 2 NO2", e)
		}
		if !(ks[i] > 0) || math.IsInf(ks[i], 0) {
			return nil, fmt.Errorf("K = %g: want a number above 0", ks[i])
		}
		parts[i] = map[int]float64{}
		for j, side := range []string{left, right} {
			for _, term := range strings.Split(side, " + ") {
				f := strings.Fields(term)
				n := 1.0
				if len(f) == 2 {
					var err error
					if n, err = strconv.ParseFloat(f[0], 64); err != nil || !(n > 0) || math.IsInf(n, 0) {
						return nil, fmt.Errorf("%q: %q is not a coefficient", e, f[0])
					}
					f = f[1:]
				}
				if len(f) != 1 {
					return nil, fmt.Errorf("%q: want substances with \" + \" between them", e)
				}
				if j == 0 {
					n = -n
				}
				parts[i][s.index(f[0])] += n
			}
		}
	}
	for _, x := range strings.Split(start, ",") {
		// The name may have a charge, but no equals sign.
		name, value, ok := strings.Cut(strings.TrimSpace(x), "=")
		n, err := strconv.ParseFloat(value, 64)
		if !ok || err != nil || name == "" {
			return nil, fmt.Errorf("-start %s: want amounts in mol such as N2O4=1,NO2=0.5", start)
		}
		s.Mix.N[s.index(name)] = n
	}
	for i := range equations {
		nu := make([]float64, len(s.Names))
		for j, n := range parts[i] {
			nu[j] = n
		}
		s.Rs = append(s.Rs, eq.Reaction{Nu: nu, LnK: math.Log(ks[i])})
	}
	return s, nil
}
