// Command hood follows the molecules of a vapour in a ventilated box after the last drop has evaporated
// (docs/plan/volumes/F2.md, Chapter 3). README.md says what it models and what it writes. It gives no advice for a real
// spill.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/F2/hood/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "hood:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("hood", flag.ContinueOnError)
	fs.SetOutput(w)
	changes := fs.Float64("changes", 6, "the air changes in an hour")
	n := fs.Int("n", 1000, "the molecules in the box at the start")
	corner := fs.Float64("corner", 0, "the part of the box that is a slow corner, 0 to 0.9")
	slow := fs.Float64("slow", 1, "how many times in an hour the corner changes its own air with the rest")
	seed := fs.Uint64("seed", 2025, "the start of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	b := model.Box{Changes: *changes, Corner: *corner, Slow: *slow}
	ts, err := b.Escape(*n, *seed)
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "a box on paper with %g air changes in an hour and %d molecules\n", *changes, *n)
	if *corner > 0 {
		fmt.Fprintf(w, "%g of the box is a corner that changes its own air %g times in an hour\n", *corner, *slow)
	}
	fmt.Fprintf(w, "%-14s%10s%12s%12s", "air changes", "minutes", "left, found", "left, exact")
	if *corner > 0 {
		fmt.Fprintf(w, "%12s", "in the corner")
	}
	fmt.Fprintln(w)
	rows := make([][]float64, 0, 61)
	for i := 0; i <= 60; i++ {
		c := float64(i) / 10
		k := 0
		for _, t := range ts {
			if t > c / *changes {
				k++
			}
		}
		found := float64(k) / float64(*n)
		left, in := b.Left(c / *changes)
		rows = append(rows, []float64{60 * c / *changes, found, left, in})
		if i%10 != 0 {
			continue
		}
		fmt.Fprintf(w, "%-14g%10.1f%12.3f%12.3f", c, 60*c / *changes, found, left)
		if *corner > 0 {
			fmt.Fprintf(w, "%12.3f", in)
		}
		fmt.Fprintln(w)
	}
	fmt.Fprintln(w, "This is arithmetic for a box. It is no advice for a real spill, and it does not say when a room is safe.")
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.Replace("go run ./F2/hood "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("left.csv", []string{"minutes", "left_found", "left_exact", "corner_exact"}, rows, 6)
}
