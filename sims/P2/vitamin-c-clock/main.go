// Command vitamin-c-clock computes the iodine and vitamin C clock of P2, Chapter 6, and runs the plan of the home lab on
// paper. All its times are simulated: no glass was mixed. README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/P2/vitamin-c-clock/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "vitamin-c-clock:", err)
		os.Exit(1)
	}
}

var laws = []struct {
	law  model.Law
	name string
}{{model.Law2019, "2019"}, {model.Law2025, "2025"}}

func run(args []string, w io.Writer) error {
	base := plan[0].Clock(model.Law2019)
	fs := flag.NewFlagSet("vitamin-c-clock", flag.ContinueOnError)
	fs.SetOutput(w)
	c0 := fs.Float64("c0", round(base.C0, 4), "vitamin C at the start, mmol/L")
	b0 := fs.Float64("b0", round(base.B0, 4), "iodine molecules at the start, mmol/L")
	m0 := fs.Float64("m0", round(base.M0, 4), "iodine atoms, with those of the molecules, mmol/L")
	p0 := fs.Float64("p0", round(base.P0, 2), "hydrogen peroxide, mmol/L; only the law of 2025 uses it")
	temp := fs.Float64("t", room, "temperature, °C")
	ea := fs.Float64("ea", model.Ea/1000, "activation energy of the slow step, kJ/mol")
	scatter := fs.Float64("scatter", 0.10, "relative scatter of a time")
	runs := fs.Int("runs", 2000, "runs of the whole plan for the precision")
	seed := fs.Uint64("seed", 14, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if *runs < 2 || !(*scatter > 0 && *scatter < 1) {
		return fmt.Errorf("want two runs or more, and a scatter between 0 and 1")
	}
	clock := func(l model.Law) model.Clock {
		c := model.New(l, *c0, *b0, *m0, *p0, *temp)
		c.Ea = *ea * 1000
		return c
	}
	sum := map[string]any{
		"note":  "simulated: no glass was mixed",
		"c0_mM": *c0, "b0_mM": *b0, "m0_mM": *m0, "p0_mM": *p0, "T_C": *temp, "Ea_kJ_per_mol": *ea,
		"scatter": *scatter, "runs": *runs, "seed": *seed,
	}
	var at [2]float64
	for i, l := range laws {
		t, err := clock(l.law).Switch()
		if err != nil {
			return err
		}
		at[i] = t
		fmt.Fprintf(w, "law of %s: the switch at %.1f s, the formula gives %.1f s\n", l.name, t, clock(l.law).Formula())
	}
	d, err := out.New(*dir, fmt.Sprintf("simulated by: go run ./P2/vitamin-c-clock -c0 %g -b0 %g -m0 %g -p0 %g -t %g -ea %g -scatter %g -runs %d -seed %d -out DIR",
		*c0, *b0, *m0, *p0, *temp, *ea, *scatter, *runs, *seed))
	if err != nil {
		return err
	}

	// The curves of one mixture, to one and a half times the switch.
	for i, l := range laws {
		end := math.Ceil(1.5*at[i]/30) * 30
		times := make([]float64, 301)
		for j := range times {
			times[j] = round(end*float64(j)/300, 6)
		}
		y, err := clock(l.law).Curve(times)
		if err != nil {
			return err
		}
		head := []string{"t_s", "iodide_mM", "iodine_mM", "vitamin_c_mM"}
		if l.law == model.Law2025 {
			head = append(head, "peroxide_mM")
		}
		rows := make([][]float64, len(times))
		for j, v := range y {
			rows[j] = []float64{times[j], round(v[model.Iodide], 6), round(v[model.Iodine], 6), round(v[model.VitaminC], 6)}
			if l.law == model.Law2025 {
				rows[j] = append(rows[j], round(v[model.Peroxide], 4))
			}
		}
		if err := d.CSV("curve-"+l.name+".csv", head, rows, 6); err != nil {
			return err
		}
	}

	// The plan of the lab: the exact times, one set of readings with scatter, and the precision of many sets.
	rows := make([][]float64, len(plan))
	for i, g := range plan {
		c := g.Clock(model.Law2019)
		rows[i] = []float64{float64(i + 1), g.V, g.I, g.P, round(total/2-g.V-g.I, 6), g.T, round(c.C0, 4), round(c.B0, 4), round(c.M0, 4), round(c.P0, 2)}
	}
	for _, l := range laws {
		exact := make([]float64, len(plan))
		wait := 0.0
		for i, g := range plan {
			c := g.Clock(l.law)
			c.Ea = *ea * 1000
			if exact[i], err = c.Switch(); err != nil {
				return err
			}
			wait += exact[i]
		}
		read := scatterTimes(exact, *scatter, *seed, 0)
		for i := range plan {
			rows[i] = append(rows[i], round(exact[i], 1), read[i])
		}
		one, e, err := analyse(read, *scatter)
		if err != nil {
			return err
		}
		var b, n, p, a stat.Sample
		near := 0
		for r := range *runs {
			x, _, err := analyse(scatterTimes(exact, *scatter, *seed, uint64(r+1)), *scatter)
			if err != nil {
				return err
			}
			b.Add(x.B0)
			n.Add(x.OrderI)
			p.Add(x.OrderP)
			a.Add(x.Ea)
			if math.Abs(x.Measured/x.Predicted-1) < 0.15 {
				near++
			}
		}
		fmt.Fprintf(w, "the plan with the law of %s: all the waits together %.0f min\n", l.name, wait/60)
		fmt.Fprintf(w, "  one set of readings: b0 %.2f mmol/L, order in iodide %.2f +- %.2f, in peroxide %.2f +- %.2f, Ea %.1f +- %.1f kJ/mol, new mixture %.0f s for a prediction of %.0f s\n",
			one.B0, one.OrderI, e.OrderI, one.OrderP, e.OrderP, one.Ea, e.Ea, one.Measured, one.Predicted)
		fmt.Fprintf(w, "  %d sets: b0 %.2f +- %.2f, order in iodide %.2f +- %.2f, in peroxide %.2f +- %.2f, Ea %.1f +- %.1f, prediction within 15 %% in %.0f %%\n",
			*runs, b.Mean(), b.SD(), n.Mean(), n.SD(), p.Mean(), p.SD(), a.Mean(), a.SD(), 100*float64(near)/float64(*runs))
		sum["law_"+l.name] = map[string]any{
			"switch_s": round(at[l.law], 2), "formula_s": round(clock(l.law).Formula(), 2), "all_waits_min": round(wait/60, 1),
			"one_set": map[string]float64{
				"b0_mM": round(one.B0, 3), "order_iodide": round(one.OrderI, 3), "order_iodide_error": round(e.OrderI, 3),
				"order_peroxide": round(one.OrderP, 3), "order_peroxide_error": round(e.OrderP, 3),
				"Ea_kJ_per_mol": round(one.Ea, 2), "Ea_error_kJ_per_mol": round(e.Ea, 2),
				"predicted_s": round(one.Predicted, 1), "mean_of_three_s": round(one.Measured, 1),
			},
			"many_sets": map[string]float64{
				"b0_mM": round(b.Mean(), 3), "b0_sd_mM": round(b.SD(), 3),
				"order_iodide": round(n.Mean(), 3), "order_iodide_sd": round(n.SD(), 3),
				"order_peroxide": round(p.Mean(), 3), "order_peroxide_sd": round(p.SD(), 3),
				"Ea_kJ_per_mol": round(a.Mean(), 2), "Ea_sd_kJ_per_mol": round(a.SD(), 2),
				"prediction_within_15_percent": round(float64(near)/float64(*runs), 3),
			},
		}
	}
	head := []string{"glass", "vitamin_c_stock_mL", "iodine_stock_mL", "peroxide_mL", "water_in_a_mL", "T_C", "c0_mM", "b0_mM", "m0_mM", "p0_mM",
		"simulated_2019_exact_s", "simulated_2019_reading_s", "simulated_2025_exact_s", "simulated_2025_reading_s"}
	if err := d.CSV("readings-simulated.csv", head, rows, 6); err != nil {
		return err
	}
	return d.JSON("summary.json", sum)
}

// round keeps some decimals, so that a value near zero is the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
