// A ladder of levels from a list of spectral lines, for Section 5.4 of P1.
//
//	go run ./P1/levels-from-lines 121.57 656.46 102.57
//
// The numbers are wavelengths in empty space, in nm. The program looks for the shortest ladder of levels on which every
// line is the difference of two levels, to 0.003 eV. The ladder upside down gives the same lines, and lines alone cannot
// tell the two apart.
package main

import (
	"fmt"
	"io"
	"math"
	"os"
	"slices"
	"strconv"
)

const (
	hc  = 1239.84 // eV nm
	tol = 0.003   // eV
)

// region ladder
// ladder adds at most more levels, until each line is a difference.
func ladder(levels, lines []float64, more int) []float64 {
	open := unexplained(levels, lines)
	if len(open) == 0 {
		return levels
	}
	if more == 0 {
		return nil
	}
	for _, line := range open {
		for _, e := range levels {
			for _, next := range []float64{e + line, e - line} {
				try := append(slices.Clone(levels), next)
				if found := ladder(try, lines, more-1); found != nil {
					return found
				}
			}
		}
	}
	return nil
}

// endregion

// unexplained gives the lines that are no difference of two levels.
func unexplained(levels, lines []float64) (open []float64) {
	for _, line := range lines {
		if !slices.ContainsFunc(levels, func(a float64) bool {
			return slices.ContainsFunc(levels, func(b float64) bool { return math.Abs(a-b-line) < tol })
		}) {
			open = append(open, line)
		}
	}
	return open
}

// shortest gives the ladder with the fewest levels, from the lowest one, which is at 0.
func shortest(lines []float64) []float64 {
	for more := 0; ; more++ { // it ends: one new level for each line is always enough
		if found := ladder([]float64{0}, lines, more); found != nil {
			slices.Sort(found)
			low := found[0]
			for i := range found {
				found[i] -= low
			}
			return found
		}
	}
}

func run(args []string, w io.Writer) error {
	if len(args) == 0 || len(args) > 8 {
		return fmt.Errorf("give one to eight wavelengths in nm")
	}
	var lines []float64
	for _, a := range args {
		nm, err := strconv.ParseFloat(a, 64)
		if err != nil || !(nm >= 10 && nm <= 1e5) {
			return fmt.Errorf("%q is no wavelength between 10 and 100000 nm", a)
		}
		lines = append(lines, hc/nm)
	}
	levels := shortest(lines)
	fmt.Fprintf(w, "%d lines, %d levels (eV above the lowest):", len(lines), len(levels))
	for _, e := range levels {
		fmt.Fprintf(w, " %.2f", e)
	}
	fmt.Fprint(w, "\nor upside down:")
	for i := range levels {
		fmt.Fprintf(w, " %.2f", levels[len(levels)-1]-levels[len(levels)-1-i])
	}
	fmt.Fprintln(w)
	return nil
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "levels-from-lines:", err)
		os.Exit(2)
	}
}
