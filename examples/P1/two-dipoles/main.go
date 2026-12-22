// Two dipoles of Section 14.3 of P1, one of which turns. The energy is the sum of four pairs of charges.
//
//	go run ./P1/two-dipoles
//	go run ./P1/two-dipoles -moment 1.08 -distance 400
//	go run ./P1/two-dipoles -length 100
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
)

const (
	whole = 138935.5 // kJ/mol for two whole charges 1 pm apart
	debye = 0.04803  // D for two whole charges, plus and minus, 1 pm apart
)

// region energy
// energy adds up the four pairs of charges of two dipoles, in kJ/mol.
// Each has the moment mu (D) and a plus and a minus the length d (pm)
// apart. The middles are at the distance r (pm). The first points along
// the line to the second, and the second is turned by an angle.
func energy(mu, d, r, angle float64) float64 {
	q := mu / debye / d // in whole charges
	sum := 0.0
	for _, a := range []float64{-1, 1} { // minus and plus of the first
		for _, b := range []float64{-1, 1} { // and of the second
			along := r + b*d/2*math.Cos(angle) - a*d/2
			across := b * d / 2 * math.Sin(angle)
			sum += whole * (a * q) * (b * q) / math.Hypot(along, across)
		}
	}
	return sum
}

// endregion

func run(args []string, w io.Writer) error {
	f := flag.NewFlagSet("two-dipoles", flag.ContinueOnError)
	f.SetOutput(io.Discard)
	mu := f.Float64("moment", 1.85, "the dipole moment, D")
	r := f.Float64("distance", 300, "the distance, pm")
	d := f.Float64("length", 1, "the distance of plus and minus in each dipole, pm")
	if err := f.Parse(args); err != nil {
		return err
	}
	if !(*mu >= 0 && *mu <= 20) || !(*r >= 100 && *r <= 10000) || !(*d >= 1 && *d <= 0.8**r) || f.NArg() > 0 {
		return fmt.Errorf("the moment goes from 0 to 20 D, the distance from 100 to 10000 pm, and the length from 1 pm to 0.8 of the distance")
	}
	fmt.Fprintln(w, "angle  kJ/mol")
	for a := 0; a <= 180; a += 15 {
		fmt.Fprintf(w, "%5d %7.1f\n", a, math.Round(10*energy(*mu, *d, *r, float64(a)*math.Pi/180))/10+0)
	}
	return nil
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "two-dipoles:", err)
		os.Exit(2)
	}
}
