// Command one-by-one runs the vitamin C clock with single molecules and compares it with the smooth rate equations
// (docs/plan/roadmap/P-physical.md, P2, Chapter 6). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/P2/one-by-one/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "one-by-one:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("one-by-one", flag.ContinueOnError)
	fs.SetOutput(w)
	c0 := fs.Float64("c0", model.C0, "vitamin C at the start, mmol/L")
	m0 := fs.Float64("m0", model.M0, "iodine atoms, mmol/L")
	k0 := fs.Float64("k0", 1000*model.K0, "constant of the slow step, L/(mol s)")
	ratio := fs.Float64("ratio", model.K1/model.K0, "k1/k0, how much faster the fast step is")
	n := fs.Int("n", 20, "molecules of vitamin C in the small box")
	runs := fs.Int("runs", 2000, "runs for each number of molecules in spread.csv")
	end := fs.Float64("end", 300, "the last time, s")
	seed := fs.Uint64("seed", 2019, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if *runs < 2 || !(*end > 0) {
		return fmt.Errorf("want two runs or more, and an end after 0")
	}
	c := model.Clock{C0: *c0, M0: *m0, K0: *k0 / 1000, K1: *ratio * *k0 / 1000}
	at, err := c.Switch()
	if err != nil {
		return err
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P2/one-by-one -c0 %g -m0 %g -k0 %g -ratio %g -n %d -runs %d -end %g -seed %d -out DIR",
		*c0, *m0, *k0, *ratio, *n, *runs, *end, *seed))
	if err != nil {
		return err
	}

	times := make([]float64, 301)
	for i := range times {
		times[i] = *end * float64(i) / 300
	}
	y, err := c.Curve(times)
	if err != nil {
		return err
	}
	var rows [][]float64
	for i, t := range times {
		rows = append(rows, []float64{t, round(y[i][model.Iodide], 6), round(y[i][model.Iodine], 6), round(y[i][model.VitaminC], 6)})
	}
	if err := d.CSV("curve.csv", []string{"t_s", "iodide_mM", "iodine_mM", "vitamin_c_mM"}, rows, 6); err != nil {
		return err
	}

	// Five boxes with n molecules of vitamin C each: the molecules of iodine and of vitamin C.
	const boxes = 5
	head := []string{"t_s"}
	rows = make([][]float64, len(times))
	for i, t := range times {
		rows[i] = []float64{t}
	}
	for r := range boxes {
		head = append(head, fmt.Sprintf("iodine_%d", r+1), fmt.Sprintf("vitamin_c_%d", r+1))
		k, err := c.Run(*n, *seed, uint64(r+1), times)
		if err != nil {
			return err
		}
		for i := range times {
			rows[i] = append(rows[i], float64(k[i][model.Iodine]), float64(k[i][model.VitaminC]))
		}
	}
	if err := d.CSV("boxes.csv", head, rows, 6); err != nil {
		return err
	}

	rows = nil
	fmt.Fprintf(w, "smooth curve: the switch at %.2f s; the formula c0/(k0 m0^2) gives %.2f s\n", at, c.Formula())
	for _, m := range []int{5, 20, 80, 320, 1280} {
		var s stat.Sample
		for r := range *runs {
			x, err := c.RunSwitch(m, *seed, uint64(r+1))
			if err != nil {
				return err
			}
			s.Add(x)
		}
		mean, sd := c.Law(m)
		rows = append(rows, []float64{float64(m), s.Mean(), s.Err(), s.SD(), mean, sd})
		fmt.Fprintf(w, "%5d molecules of vitamin C: the switch at %.1f s with the spread %.1f s; a fast step with no delay gives %.1f and %.1f\n",
			m, s.Mean(), s.SD(), mean, sd)
	}
	if err := d.CSV("spread.csv", []string{"molecules", "mean_s", "mean_error_s", "sd_s", "law_mean_s", "law_sd_s"}, rows, 6); err != nil {
		return err
	}
	return d.JSON("summary.json", map[string]any{
		"c0_mM": *c0, "m0_mM": *m0, "k0_per_M_s": *k0, "k1_over_k0": *ratio, "molecules": *n, "runs": *runs, "seed": *seed,
		"switch_s": round(at, 4), "formula_s": round(c.Formula(), 4),
	})
}

// round keeps some decimals, so that a value near zero is the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
