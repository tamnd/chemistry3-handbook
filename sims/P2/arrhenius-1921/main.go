// Command arrhenius-1921 fits the rates of N2O5 that Daniels and Johnston published in 1921: the order from the
// readings, k at each temperature and the activation energy with its error. README.md says what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"

	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "arrhenius-1921:", err)
		os.Exit(1)
	}
}

// Ea of the authors is 24,700 cal/mol (page 71), in kJ/mol here.
const eaAuthors = 24700 * 4.184 / 1000

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("arrhenius-1921", flag.ContinueOnError)
	fs.SetOutput(w)
	data := fs.String("data", "../data/P2/daniels-johnston-1921/extract", "the folder with the tables of the paper")
	leave := fs.Float64("leave", math.NaN(), "a temperature in °C that the fit leaves out")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	rates, err := readTable(filepath.Join(*data, "rate-constants.csv"), "T_C", "T_K", "k_per_s")
	if err != nil {
		return err
	}
	command := "go run ./P2/arrhenius-1921"
	var used []point
	var left *point
	for _, r := range rates {
		p := point{r[0], r[1], r[2]}
		if p.C == *leave {
			left = &p
			continue
		}
		used = append(used, p)
	}
	if !math.IsNaN(*leave) {
		if left == nil {
			return fmt.Errorf("the paper has no k at %g °C", *leave)
		}
		command += fmt.Sprintf(" -leave %g", *leave)
	}
	d, err := out.New(*dir, command+" -out DIR")
	if err != nil {
		return err
	}
	sum := map[string]any{"source": "doi:10.1021/ja01434a007", "Ea_of_the_authors_kJ_per_mol": round(eaAuthors, 1)}

	// The order from the readings of two runs.
	for _, r := range []struct{ run, c int }{{26, 55}, {11, 35}} {
		t, c, start, err := readRun(filepath.Join(*data, fmt.Sprintf("run-%d.csv", r.run)))
		if err != nil {
			return err
		}
		o, err := compare(t, c)
		if err != nil {
			return err
		}
		fmt.Fprintf(w, "run %d at %d °C: k = %.5f +- %.5f per min; the line of ln c misses %.2f %% of the spread, the line of 1/c %.1f %%; order from the differences %.2f +- %.2f\n",
			r.run, r.c, -o.ln.B, o.ln.ErrB, 100*o.missLn, 100*o.missInv, o.order.B, o.order.ErrB)
		rows := make([][]float64, len(t))
		for i := range t {
			rows[i] = []float64{t[i], round(c[i], 1), round(math.Log(c[i]), 6), round(o.ln.A+o.ln.B*t[i], 6), round(1/c[i], 9), round(o.inv.A+o.inv.B*t[i], 9)}
		}
		if err := d.CSV(fmt.Sprintf("run-%d.csv", r.run), []string{"t_min", "left_mmHg", "ln_left", "ln_line", "inverse_left_per_mmHg", "inverse_line_per_mmHg"}, rows, 8); err != nil {
			return err
		}
		// The same line with a start pressure that is 1 mmHg lower or higher.
		var off [2]float64
		for i, by := range []float64{-1, 1} {
			moved := make([]float64, len(c))
			for j := range c {
				moved[j] = c[j] + by
			}
			m, err := compare(t, moved)
			if err != nil {
				return err
			}
			off[i] = -m.ln.B
		}
		fmt.Fprintf(w, "  with the pressure of the start 1 mmHg lower or higher: k = %.5f or %.5f per min\n", off[0], off[1])
		// The same line for the readings until four fifths have reacted.
		most := len(c)
		for most > 0 && c[most-1] < 0.2*start {
			most--
		}
		early, err := compare(t[:most], c[:most])
		if err != nil {
			return err
		}
		fmt.Fprintf(w, "  until four fifths have reacted, %d of %d readings: k = %.5f +- %.5f per min\n", most, len(c), -early.ln.B, early.ln.ErrB)
		sum[fmt.Sprintf("run_%d", r.run)] = map[string]float64{
			"k_per_min_until_four_fifths": round(-early.ln.B, 6), "k_error_per_min_until_four_fifths": round(early.ln.ErrB, 6),
			"k_per_min_start_1_mmHg_lower": round(off[0], 6), "k_per_min_start_1_mmHg_higher": round(off[1], 6),
			"T_C": float64(r.c), "k_per_min": round(-o.ln.B, 6), "k_error_per_min": round(o.ln.ErrB, 6),
			"missed_by_the_line_of_ln": round(o.missLn, 6), "missed_by_the_line_of_inverse": round(o.missInv, 5),
			"order_from_differences": round(o.order.B, 3), "order_error": round(o.order.ErrB, 3),
		}
	}

	// The order from the 14 runs: with the order n, the average k of a run goes as the start pressure to the power n - 1.
	table, err := readTable(filepath.Join(*data, "table-2-averages.csv"), "T_C", "run", "Pi_mmHg", "k_e3_per_min")
	if err != nil {
		return err
	}
	rel := relative(table)
	rows := make([][]float64, len(table))
	for i, r := range table {
		rows[i] = append(append([]float64{}, r...), round(rel[i], 4))
	}
	if err := d.CSV("fourteen-runs.csv", []string{"T_C", "run", "Pi_mmHg", "k_e3_per_min", "k_over_mean"}, rows, 6); err != nil {
		return err
	}
	between := map[string]float64{}
	for _, without := range []float64{0, 25} {
		var some [][]float64
		for _, r := range table {
			if r[1] != without {
				some = append(some, r)
			}
		}
		l, err := betweenRuns(some)
		if err != nil {
			return err
		}
		name := "all_runs"
		if without != 0 {
			name = "without_run_25"
		}
		fmt.Fprintf(w, "order from the start pressures of %d runs: %.3f +- %.3f\n", len(some), 1+l.B, l.ErrB)
		between[name], between[name+"_error"] = round(1+l.B, 3), round(l.ErrB, 3)
	}
	sum["order_between_runs"] = between

	// The line of ln k against 1/T.
	f, err := arrhenius(used)
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "Ea = %.1f +- %.1f kJ/mol from %d temperatures, ln(A s) = %.1f +- %.1f; the authors have %.1f kJ/mol\n", f.Ea, f.EaErr, len(used), f.LnA, f.LnAErr, eaAuthors)
	sum["temperatures"] = len(used)
	sum["Ea_kJ_per_mol"], sum["Ea_error_kJ_per_mol"] = round(f.Ea, 2), round(f.EaErr, 2)
	sum["ln_A_per_s"], sum["ln_A_error"] = round(f.LnA, 2), round(f.LnAErr, 2)
	rows = rows[:0]
	for _, p := range used {
		x := f.LnA - f.Ea*1000/(gas*p.T)
		rows = append(rows, []float64{p.C, p.T, round(1000/p.T, 6), p.K, round(math.Log(p.K), 6), round(x, 6), round(math.Log(p.K)-x, 6)})
	}
	if err := d.CSV("arrhenius.csv", []string{"T_C", "T_K", "inverse_T_e3_per_K", "k_per_s", "ln_k", "ln_line", "residual"}, rows, 8); err != nil {
		return err
	}

	// Each temperature from the rest.
	rows = rows[:0]
	for i, p := range used {
		if len(used) < 4 {
			break
		}
		rest := append(append([]point{}, used[:i]...), used[i+1:]...)
		g, err := arrhenius(rest)
		if err != nil {
			return err
		}
		k, factor, err := predict(rest, p.T)
		if err != nil {
			return err
		}
		rows = append(rows, []float64{p.C, round(g.Ea, 2), round(g.EaErr, 2), k, round(factor, 4), p.K, round(p.K/k, 4)})
		if p.C == 0 {
			fmt.Fprintf(w, "0 °C from the other five: k = %.2e per s, within a factor of %.2f; the paper has %.3e\n", k, factor, p.K)
		}
	}
	if err := d.CSV("leave-one-out.csv", []string{"T_C", "Ea_kJ_per_mol", "Ea_error_kJ_per_mol", "k_predicted_per_s", "one_sigma_factor", "k_measured_per_s", "measured_over_predicted"}, rows, 5); err != nil {
		return err
	}
	if left != nil {
		k, factor, err := predict(used, left.T)
		if err != nil {
			return err
		}
		fmt.Fprintf(w, "%g °C, left out: the line gives k = %.2e per s, within a factor of %.2f; the paper has %.3e\n", left.C, k, factor, left.K)
		sum["left_out"] = map[string]float64{"T_C": left.C, "k_predicted_per_s": signif(k, 5), "one_sigma_factor": round(factor, 4), "k_measured_per_s": left.K}
	}
	return d.JSON("summary.json", sum)
}

// round keeps some decimals and signif some digits, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}

func signif(x float64, digits int) float64 {
	return round(x, digits-1-int(math.Floor(math.Log10(math.Abs(x)))))
}
