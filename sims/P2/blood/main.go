// Command blood lets strong acid into the buffer of the blood, once in a bottle with a lid and once in a body that
// breathes (docs/plan/volumes/P2.md, Chapter 9). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/P2/blood/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "blood:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("blood", flag.ContinueOnError)
	fs.SetOutput(w)
	b := model.Blood{}
	fs.Float64Var(&b.Base, "base", model.Bicarb, "the hydrogencarbonate at the start, in mmol/L")
	fs.Float64Var(&b.Pressure, "pressure", model.AtRest, "the pressure of carbon dioxide in kPa")
	acid := fs.Float64("acid", 10, "the strong acid that goes in, in mmol/L")
	to := fs.Float64("to", 30, "the last amount of acid in curve.csv, in mmol/L")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	fmt.Fprintf(w, "%-24s%8s%8s%10s%10s\n", "", "pH", "HCO3-", "CO2", "capacity")
	for _, x := range []float64{0, *acid} {
		c, err := b.Closed(x)
		if err != nil {
			return err
		}
		o, err := b.Open(x)
		if err != nil {
			return err
		}
		fmt.Fprintf(w, "%-24s%8.2f%8.2f%10.2f%10.1f\n", fmt.Sprintf("%g mmol/L, closed", x), c.PH, c.HCO3, c.CO2, c.Capacity)
		fmt.Fprintf(w, "%-24s%8.2f%8.2f%10.2f%10.1f\n", fmt.Sprintf("%g mmol/L, open", x), o.PH, o.HCO3, o.CO2, o.Capacity)
	}
	if *dir == "" {
		return nil
	}
	if !(*to > 0) {
		return fmt.Errorf("want -to above 0")
	}
	var rows [][]float64
	for i := range 301 {
		x := *to * float64(i) / 300
		c, err := b.Closed(x)
		if err != nil {
			return err
		}
		o, err := b.Open(x)
		if err != nil {
			return err
		}
		rows = append(rows, []float64{x, c.PH, o.PH, c.HCO3, c.CO2, o.HCO3, o.CO2})
	}
	d, err := out.New(*dir, strings.Replace("go run ./P2/blood "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("curve.csv", []string{"acid_mmol_L", "pH_closed", "pH_open", "HCO3_closed", "CO2_closed", "HCO3_open", "CO2_open"}, rows, 6)
}
