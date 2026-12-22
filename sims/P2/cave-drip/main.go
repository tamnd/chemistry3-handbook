// Command cave-drip follows a litre of water that takes up carbon dioxide in the soil, dissolves limestone, and gives
// the gas and some of the stone back in a cave (docs/plan/volumes/P2.md, Chapter 10). README.md says what it models and
// what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/P2/cave-drip/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "cave-drip:", err)
		os.Exit(1)
	}
}

func round(x float64, decimals int) float64 {
	p := math.Pow(10, float64(decimals))
	return math.Round(x*p) / p
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("cave-drip", flag.ContinueOnError)
	fs.SetOutput(w)
	t := fs.Float64("t", 25, "the temperature of the water in °C, 0 to 90")
	below := fs.Float64("below", 0.010, "the pressure of carbon dioxide in the soil, in bar")
	above := fs.Float64("above", 4.2e-4, "the pressure of carbon dioxide in the air of the cave, in bar")
	closed := fs.Bool("closed", false, "the water leaves the soil air before it meets the stone")
	x := model.Water{}
	fs.Float64Var(&x.Magnesium, "magnesium", 0, "Mg++ in mol/L that came into the water as hydrogencarbonate")
	fs.Float64Var(&x.Salt, "salt", 0, "a salt such as NaCl that is there too, in mol/L; it counts only with -activity")
	fs.BoolVar(&x.Activity, "activity", false, "use activity coefficients of Debye and Hückel")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	if !(*t >= 0 && *t <= 90) {
		return fmt.Errorf("the constants are good from 0 to 90 °C")
	}
	x.K = model.At(*t)
	stand := func(p float64, closed bool) (model.State, error) {
		if !closed {
			return x.Open(p)
		}
		s, err := x.Gas(p, 0)
		if err != nil {
			return s, err
		}
		return x.Closed(s.Carbon())
	}
	soil, err := stand(*below, *closed)
	if err != nil {
		return err
	}
	gone, err := x.Gas(*above, soil.Ca)
	if err != nil {
		return err
	}
	cave, err := x.Open(*above)
	if err != nil {
		return err
	}
	names := []string{"in the rock, full of stone", "in the cave, the gas has left", "in the cave, at rest with stone"}
	fmt.Fprintf(w, "%-36s%8s%12s%12s%12s\n", "", "pH", "Ca, mmol/L", "stone, mg/L", "Omega")
	var steps [][]float64
	for i, s := range []model.State{soil, gone, cave} {
		fmt.Fprintf(w, "%-36s%8.2f%12.3f%12.1f%12.2f\n", names[i], s.PH, 1000*s.Ca, model.Mass*1000*s.Ca, s.Omega)
		steps = append(steps, []float64{float64(i + 1), round(s.PH, 4), s.Pressure, 1000 * s.Ca, 1000 * s.CO2, 1000 * s.HCO3, 1000 * s.CO3, 1000 * s.H, 1000 * s.OH, s.Omega})
	}
	left := model.Stone(soil, cave)
	if left >= 0 {
		fmt.Fprintf(w, "each litre leaves %.1f mg of stone in the cave\n", left)
	} else {
		fmt.Fprintf(w, "each litre takes %.1f mg of stone from the cave\n", -left)
	}
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.Replace("go run ./P2/cave-drip "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	if err := d.CSV("steps.csv", []string{"step", "pH", "co2_bar", "ca_mmol_per_L", "co2_mmol_per_L", "hco3_mmol_per_L", "co3_mmol_per_L", "h_mmol_per_L", "oh_mmol_per_L", "omega"}, steps, 6); err != nil {
		return err
	}
	var rows [][]float64
	for i := range 81 {
		p := math.Pow(10, -4+float64(i)/20)
		row := []float64{p}
		for _, closed := range []bool{false, true} {
			s, err := stand(p, closed)
			if err != nil {
				return err
			}
			row = append(row, round(s.PH, 4), 1000*s.Ca, 1000*model.Mass*s.Ca)
		}
		rows = append(rows, row)
	}
	if err := d.CSV("calcite.csv", []string{"co2_bar", "pH", "ca_mmol_per_L", "calcite_mg_per_L", "pH_closed", "ca_closed_mmol_per_L", "calcite_closed_mg_per_L"}, rows, 6); err != nil {
		return err
	}
	return d.JSON("summary.json", map[string]any{
		"celsius": *t, "below_bar": *below, "above_bar": *above, "stone_mg_per_L": round(left, 2),
		"pKw": round(-x.K.W, 3), "pKH_bar": round(-x.K.H, 3), "pK1": round(-x.K.C1, 3), "pK2": round(-x.K.C2, 3), "pKsp": round(-x.K.Sol, 3),
	})
}
