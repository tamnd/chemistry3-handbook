// Command isotope-pattern computes the mass spectrum of a formula from the isotopes of its elements
// (docs/plan/volumes/P1.md, Chapter 4). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"maps"
	"math"
	"os"
	"slices"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/P1/isotope-pattern/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "isotope-pattern:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("isotope-pattern", flag.ContinueOnError)
	fs.SetOutput(w)
	formula := fs.String("formula", "Cl2", "the formula of the molecule")
	mix := fs.String("mix", "", "other shares for one element, in percent and in the order of the mass, as Cl=50,50")
	least := fs.Float64("least", 0.01, "leave out peaks with less than this many percent of all molecules")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if !(*least >= 0 && *least < 100) {
		return fmt.Errorf("want a least share of 0 or more and below 100 percent")
	}
	atoms, err := model.Parse(*formula)
	if err != nil {
		return err
	}
	isotopes, err := change(*mix)
	if err != nil {
		return err
	}
	peaks, err := model.Pattern(atoms, isotopes)
	if err != nil {
		return err
	}
	command := fmt.Sprintf("go run ./P1/isotope-pattern -formula '%s' -least %g -out DIR", *formula, *least)
	if *mix != "" {
		command += " -mix " + *mix
	}
	d, err := out.New(*dir, command)
	if err != nil {
		return err
	}

	top := slices.MaxFunc(peaks, func(a, b model.Peak) int {
		if a.Share < b.Share {
			return -1
		}
		return 1
	})
	var rows [][]float64
	shown := 0.0
	fmt.Fprintln(w, "mass number   mean mass (u)   percent of all   percent of the highest")
	for _, p := range peaks {
		if 100*p.Share < *least {
			continue
		}
		shown += p.Share
		fmt.Fprintf(w, "%11d   %13.4f   %14.2f   %22.1f\n", p.A, p.Mass, 100*p.Share, 100*p.Share/top.Share)
		rows = append(rows, []float64{float64(p.A), round(p.Mass, 5), round(100*p.Share, 5), round(100*p.Share/top.Share, 4)})
	}
	if err := d.CSV("pattern.csv", []string{"mass_number", "mean_mass_u", "percent_of_all", "percent_of_highest"}, rows, 9); err != nil {
		return err
	}
	fmt.Fprintf(w, "mean of all molecules: %.3f u, or %.3f g/mol\n", model.Mean(peaks), model.Mean(peaks))
	return d.JSON("summary.json", map[string]any{
		"formula": *formula, "peaks": len(peaks), "peaks_shown": len(rows), "percent_not_shown": round(100*(1-shown), 5),
		"highest": top.A, "mean_mass_u": round(model.Mean(peaks), 5),
	})
}

// change gives the natural isotopes, with new shares for one element when mix asks for it.
func change(mix string) (map[string][]model.Isotope, error) {
	if mix == "" {
		return model.Natural, nil
	}
	name, list, _ := strings.Cut(mix, "=")
	old, parts := model.Natural[name], strings.Split(list, ",")
	if len(old) == 0 || len(parts) != len(old) {
		return nil, fmt.Errorf("-mix %s: want an element and one share for each of its isotopes, as Cl=50,50", mix)
	}
	isotopes := maps.Clone(model.Natural)
	isotopes[name] = slices.Clone(old)
	sum := 0.0
	for i, s := range parts {
		x, err := strconv.ParseFloat(s, 64)
		if err != nil {
			return nil, fmt.Errorf("-mix %s: %q is not a number", mix, s)
		}
		isotopes[name][i].Share = x / 100
		sum += x
	}
	if !(math.Abs(sum-100) < 0.5) {
		return nil, fmt.Errorf("-mix %s: the shares add up to %g percent", mix, sum)
	}
	return isotopes, nil
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
