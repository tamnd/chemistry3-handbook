// The rule of n + l from Section 7.3 of P1, and the elements that do not follow it.
//
//	go run ./P1/fill-the-levels 34    # the electrons of selenium in the order of filling
//	go run ./P1/fill-the-levels       # the elements 1 to 108 whose list has something else
package main

import (
	_ "embed"
	"fmt"
	"io"
	"os"
	"slices"
	"strconv"
	"strings"
)

// region fill
// fill puts the electrons into the subshells by the rule of n + l.
func fill(electrons int) (list []string) {
	for sum := 1; ; sum++ {
		for l := (sum - 1) / 2; l >= 0; l-- { // smaller n first
			e := min(electrons, 2*(2*l+1))
			if e == 0 {
				return list
			}
			list = append(list, fmt.Sprintf("%d%c%d", sum-l, "spdf"[l], e))
			electrons -= e
		}
	}
}

// endregion

const last = 120 // up to 8s; after it comes 5g

// The ground states of the elements 1 to 108, one line for each: symbol, core, subshells. They are those of elements.yaml, and
// Section 7.5 of P1 has the source. For 104 to 108 they are calculated and not measured.
//
//go:embed ground-states.txt
var groundStates string

type atom struct {
	symbol    string
	subshells []string // sorted by name
}

// atoms reads the list and writes out the cores.
func atoms() []atom {
	var out []atom
	full := map[string][]string{}
	for _, line := range strings.Split(strings.TrimSpace(groundStates), "\n") {
		f := strings.Fields(line)
		a := atom{symbol: f[0]}
		for _, r := range f[1:] {
			if core, ok := strings.CutPrefix(r, "["); ok {
				a.subshells = append(a.subshells, full[strings.TrimSuffix(core, "]")]...)
			} else {
				a.subshells = append(a.subshells, r)
			}
		}
		slices.Sort(a.subshells)
		full[a.symbol] = a.subshells
		out = append(out, a)
	}
	return out
}

// differ gives the numbers of the elements that do not follow the rule.
func differ(list []atom) (numbers []int) {
	for i, a := range list {
		if !slices.Equal(a.subshells, slices.Sorted(slices.Values(fill(i+1)))) {
			numbers = append(numbers, i+1)
		}
	}
	return numbers
}

// but gives the entries of a that are not in b.
func but(a, b []string) string {
	var out []string
	for _, r := range a {
		if !slices.Contains(b, r) {
			out = append(out, r)
		}
	}
	return strings.Join(out, " ")
}

func run(args []string, w io.Writer) error {
	if len(args) == 1 {
		n, err := strconv.Atoi(args[0])
		if err != nil || n < 1 || n > last {
			return fmt.Errorf("%q is no number of electrons from 1 to %d", args[0], last)
		}
		fmt.Fprintln(w, strings.Join(fill(n), " "))
		return nil
	}
	if len(args) > 1 {
		return fmt.Errorf("give one number of electrons, or none")
	}
	list := atoms()
	numbers := differ(list)
	for _, z := range numbers {
		a, rule := list[z-1], slices.Sorted(slices.Values(fill(z)))
		fmt.Fprintf(w, "%3d %-2s  %-13s and not  %s\n", z, a.symbol, but(a.subshells, rule), but(rule, a.subshells))
	}
	fmt.Fprintf(w, "%d of %d elements\n", len(numbers), len(list))
	return nil
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "fill-the-levels:", err)
		os.Exit(2)
	}
}
