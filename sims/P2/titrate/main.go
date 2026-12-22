// Command titrate runs a base from a burette into a flask with an acid or a mixture, and gives the pH and the buffer
// capacity at each volume (docs/plan/volumes/P2.md, Chapter 9). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strconv"
	"strings"

	ph "github.com/tamnd/chemistry3-handbook/sims/P2/ph-solver/model"
	"github.com/tamnd/chemistry3-handbook/sims/P2/titrate/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "titrate:", err)
		os.Exit(1)
	}
}

func round(x float64, decimals int) float64 {
	p := math.Pow(10, float64(decimals))
	return math.Round(x*p) / p
}

// acid reads "name:concentration:charge:pKa,pKa".
func acid(s string) (string, ph.Family, error) {
	bad := fmt.Errorf("%q: want name:concentration:charge:pKa,pKa as ethanoic:0.10:0:4.76", s)
	p := strings.Split(s, ":")
	if len(p) != 4 || p[0] == "" {
		return "", ph.Family{}, bad
	}
	conc, err1 := strconv.ParseFloat(p[1], 64)
	charge, err2 := strconv.Atoi(p[2])
	if err1 != nil || err2 != nil {
		return "", ph.Family{}, bad
	}
	f := ph.Family{Conc: conc, Charge: charge}
	for _, w := range strings.Split(p[3], ",") {
		x, err := strconv.ParseFloat(w, 64)
		if err != nil {
			return "", ph.Family{}, bad
		}
		f.PK = append(f.PK, x)
	}
	return p[0], f, nil
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("titrate", flag.ContinueOnError)
	fs.SetOutput(w)
	x := model.Titration{Flask: ph.Mix{PKw: ph.PKw}, Burette: ph.Mix{PKw: ph.PKw}}
	var names []string
	fs.Func("acid", "name:concentration:charge:pKa,pKa in the flask, once for each acid or weak base; the charge is that of the form with the most protons (default ethanoic:0.10:0:4.76)", func(s string) error {
		name, f, err := acid(s)
		names, x.Flask.Families = append(names, name), append(x.Flask.Families, f)
		return err
	})
	water := fs.Bool("water", false, "no acid in the flask: water, with -strong")
	fs.Float64Var(&x.Flask.Strong, "strong", 0, "strong ions in the flask as charge, in mol/L: Na+ counts +1 and Cl- counts -1")
	fs.Float64Var(&x.Volume, "volume", 20, "the volume in the flask at the start, in mL")
	fs.Float64Var(&x.Burette.Strong, "base", 0.10, "the strong base in the burette in mol/L; below 0 for a strong acid")
	fs.Func("weak", "name:concentration:charge:pKa,pKa in the burette in place of the strong base", func(s string) error {
		_, f, err := acid(s)
		x.Burette.Families = []ph.Family{f}
		return err
	})
	to := fs.Float64("to", 40, "the last volume from the burette, in mL")
	points := fs.Int("points", 401, "the number of volumes")
	turn := fs.Float64("indicator", 8.7, "the pH at which the indicator changes its colour")
	dilute := fs.Float64("dilute", 1, "divide the concentrations in the flask and in the burette by this number")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	if !(*to > 0) || math.IsInf(*to, 0) || *points < 2 || *points > 100000 || !(*dilute > 0) || math.IsInf(*dilute, 0) || *water && names != nil {
		return fmt.Errorf("want -to and -dilute above 0, 2 to 100000 points, and -water without -acid")
	}
	if names == nil && !*water {
		names, x.Flask.Families = []string{"ethanoic"}, []ph.Family{{Conc: 0.10, PK: []float64{4.76}}}
	}
	if x.Burette.Families != nil {
		x.Burette.Strong = 0
	}
	for _, m := range []*ph.Mix{&x.Flask, &x.Burette} {
		m.Strong /= *dilute
		for i := range m.Families {
			m.Families[i].Conc /= *dilute
		}
	}
	start, err := x.Solve(0)
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "at the start pH %.2f, capacity %.3g mol/L\n", start.PH, model.Capacity(x.Flask, start.PH))
	summary := map[string]any{"start_pH": round(start.PH, 4)}

	// the middle and the end of each step, when there is one acid and a strong base
	var steps []map[string]float64
	if len(x.Flask.Families) == 1 {
		n := 2 * len(x.Flask.Families[0].PK)
		for i := range n + 1 {
			k := float64(i) / 2
			v, ok := x.Equivalence(k)
			if !ok {
				continue
			}
			a, err := x.Solve(v)
			if err != nil {
				return err
			}
			fmt.Fprintf(w, "%6.2f mL: %g protons gone from each molecule of %s, pH %.2f\n", v, k, names[0], a.PH)
			steps = append(steps, map[string]float64{"protons_gone": k, "volume_mL": round(v, 6), "pH": round(a.PH, 4)})
		}
		summary["steps"] = steps
	}
	if v, ok := x.At(*turn); ok {
		fmt.Fprintf(w, "%6.2f mL: the indicator changes, pH %.2f\n", v, *turn)
		summary["indicator_mL"], summary["indicator_pH"] = round(v, 4), *turn
	} else {
		fmt.Fprintf(w, "the flask never comes to pH %.2f, where the indicator changes\n", *turn)
	}

	var curve, capacity [][]float64
	for i := range *points {
		v := *to * float64(i) / float64(*points-1)
		a, err := x.Solve(v)
		if err != nil {
			return err
		}
		m, err := x.Mixed(v)
		if err != nil {
			return err
		}
		curve = append(curve, []float64{round(v, 6), round(a.PH, 6), model.Capacity(m, a.PH), x.Slope(a.PH)})
	}
	for i := range 241 {
		p := 1 + float64(i)/20
		capacity = append(capacity, []float64{p, model.Capacity(x.Flask, p), model.Capacity(ph.Mix{PKw: x.Flask.PKw}, p)})
	}
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.Replace("go run ./P2/titrate "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	if err := d.CSV("curve.csv", []string{"volume_mL", "pH", "capacity_mol_per_L", "capacity_from_slope"}, curve, 6); err != nil {
		return err
	}
	if err := d.CSV("capacity.csv", []string{"pH", "capacity_mol_per_L", "water_alone"}, capacity, 6); err != nil {
		return err
	}
	return d.JSON("summary.json", summary)
}
