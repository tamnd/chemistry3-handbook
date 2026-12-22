// Command shells computes the clouds of the electrons of one atom, from hydrogen to krypton, and what it costs to take
// electrons away (docs/plan/volumes/P1.md, Chapter 8). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"slices"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/P1/shells/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "shells:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("shells", flag.ContinueOnError)
	fs.SetOutput(w)
	symbol := fs.String("atom", "Na", "the element, H to Kr")
	charge := fs.Int("charge", 0, "how many electrons are gone, for the table of the orbitals")
	take := fs.Int("take", 1, "print the prices of so many electrons, one after the other; 0 for none")
	first := fs.Int("first", 0, "print only the price of the first electron, for the elements with 1 to this many protons")
	spin := fs.Bool("spin", true, "electrons with equal spins keep out of each other's way")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	var d *out.Dir
	if *dir != "" {
		var err error
		if d, err = out.New(*dir, strings.Replace("go run ./P1/shells "+strings.Join(args, " "), *dir, "DIR", 1)); err != nil {
			return err
		}
	}
	if *first != 0 {
		return firsts(*first, *spin, d, w)
	}
	z := slices.Index(model.Symbols, *symbol)
	if z < 1 {
		return fmt.Errorf("no element %q from H to Kr", *symbol)
	}
	if *take < 0 || *take > z || *charge < 0 || *charge >= z {
		return fmt.Errorf("%s has %d electrons; the table needs at least one of them", *symbol, z)
	}
	a, err := model.Solve(z, z-*charge, *spin)
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "%d protons, %d electrons\n", a.Z, a.Count)
	fmt.Fprintln(w, "orbital  electrons   half of its cloud is   charge that is left,")
	fmt.Fprintln(w, "                     within (pm)            mean over the cloud")
	for i, r := range a.Rooms {
		fmt.Fprintf(w, "%-7s%8d%18.1f%22.2f\n", r.Name(), r.Count, a.Half(i)*model.Bohr, a.Mean(i))
	}
	if *take > 0 {
		prices, err := model.Prices(z, *take, *spin)
		if err != nil {
			return err
		}
		fmt.Fprintln(w, "electron   price (eV)")
		for i, p := range prices {
			fmt.Fprintf(w, "%-8d%13.2f\n", i+1, p)
		}
	}
	if d == nil {
		return nil
	}
	const wide, places = 600, 301 // pm
	head := []string{"r_pm"}
	for _, r := range a.Rooms {
		head = append(head, "cloud_"+r.Name()+"_per_pm", "left_"+r.Name())
	}
	rows := make([][]float64, places)
	for i := range rows {
		r := wide * float64(i) / (places - 1)
		rows[i] = []float64{r}
		for j := range a.Rooms {
			rows[i] = append(rows[i], a.Cloud(j, r/model.Bohr)/model.Bohr, a.Left(j, r/model.Bohr))
		}
	}
	return d.CSV("clouds.csv", head, rows, 6)
}

// firsts prints the price of the first electron along the table.
func firsts(last int, spin bool, d *out.Dir, w io.Writer) error {
	if last < 1 || last > model.Last {
		return fmt.Errorf("want 1 to %d elements", model.Last)
	}
	fmt.Fprintln(w, "element   price of the first electron (eV)")
	before := math.Inf(-1)
	var rows [][]float64
	for z := 1; z <= last; z++ {
		p, err := model.Prices(z, 1, spin)
		if err != nil {
			return err
		}
		note := ""
		if p[0] < before {
			note = "   a step down"
		}
		fmt.Fprintf(w, "%3d %-3s%12.2f%s\n", z, model.Symbols[z], p[0], note)
		before = p[0]
		rows = append(rows, []float64{float64(z), p[0]})
	}
	if d == nil {
		return nil
	}
	return d.CSV("first.csv", []string{"protons", "price_eV"}, rows, 4)
}
