// Two equal waves of Section 12.2 of P1: the two levels, and a drawing of the sum and the difference.
//
//	go run ./P1/two-waves -alpha -13.6 -beta -2 -distance 106
//
// Alpha and beta are in eV and are free to choose. The drawing takes two 1s waves of hydrogen at the distance in pm. Its
// scale makes each cloud hold one electron.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strings"
)

// region level
// level looks for the mix 1 : x of two equal waves, with x from lo to hi,
// for which the two equations give one and the same energy.
func level(alpha, beta, lo, hi float64) (x, energy float64) {
	differ := func(x float64) float64 {
		return (alpha + beta*x) - (beta+alpha*x)/x
	}
	for range 60 { // halve the space each time
		x = (lo + hi) / 2
		if differ(lo)*differ(x) <= 0 {
			hi = x
		} else {
			lo = x
		}
	}
	return x, alpha + beta*x
}

// endregion

const bohr = 52.918 // pm

// overlap is S for two 1s waves at the distance d, in pm.
func overlap(d float64) float64 {
	d /= bohr
	return math.Exp(-d) * (1 + d + d*d/3)
}

// height gives the wave 1 : x at a place on the line through both nuclei, which are at -d/2 and d/2. One atom alone has the
// height 1 at its nucleus.
func height(place, d, x float64) float64 {
	a, b := math.Exp(-math.Abs(place+d/2)/bohr), math.Exp(-math.Abs(place-d/2)/bohr)
	return (a + x*b) / math.Sqrt(1+x*x+2*x*overlap(d))
}

// row marks a height from -1.3 to 1.3 in a strip of 27 places, with the zero in the middle.
func row(h float64) string {
	s := []byte(strings.Repeat(" ", 27))
	s[13] = '|'
	s[13+int(math.Round(max(-13, min(13, h*10))))] = '*'
	return string(s)
}

func run(args []string, w io.Writer) error {
	f := flag.NewFlagSet("two-waves", flag.ContinueOnError)
	f.SetOutput(io.Discard)
	alpha := f.Float64("alpha", -13.6, "the energy of an electron that stays with one atom, eV")
	beta := f.Float64("beta", -2, "the coupling, eV")
	d := f.Float64("distance", 106, "the distance of the nuclei, pm")
	if err := f.Parse(args); err != nil {
		return err
	}
	if !(math.Abs(*alpha) <= 1000) || !(math.Abs(*beta) <= 1000) || !(*d >= 20 && *d <= 1000) || f.NArg() > 0 {
		return fmt.Errorf("alpha and beta go from -1000 to 1000 eV, and the distance from 20 to 1000 pm")
	}
	sum, low := level(*alpha, *beta, 0.1, 10)
	diff, high := level(*alpha, *beta, -10, -0.1)
	if *beta == 0 { // every mix has the energy alpha
		sum, diff = 1, -1
	}
	fmt.Fprintf(w, "the mix 1 : %+.3f has %.3f eV\nthe mix 1 : %+.3f has %.3f eV\n\n", sum, low, diff, high)
	fmt.Fprintf(w, "%6s  %-27s  %s\n", "pm", "         the sum", "      the difference")
	const steps = 12 // on each side of the middle
	for i := -steps; i <= steps; i++ {
		place := float64(i) * *d / steps // the nuclei are at i = -6 and 6
		mark := " "
		if i == -steps/2 || i == steps/2 {
			mark = "o"
		}
		line := fmt.Sprintf("%6.0f%s %s  %s", place, mark, row(height(place, *d, sum)), row(height(place, *d, diff)))
		fmt.Fprintln(w, strings.TrimRight(line, " "))
	}
	return nil
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "two-waves:", err)
		os.Exit(2)
	}
}
