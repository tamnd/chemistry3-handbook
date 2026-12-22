// Command busy-enzymes follows single enzymes that bind, let go and convert at random (docs/plan/volumes/P2.md, Chapter 7).
// README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/P2/busy-enzymes/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "busy-enzymes:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("busy-enzymes", flag.ContinueOnError)
	fs.SetOutput(w)
	enzymes := fs.Int("enzymes", 10, "the number of enzymes")
	substrate := fs.Int("substrate", 1000, "the molecules of substrate at the start")
	on := fs.Float64("on", 0.01, "the chance in each second that a free enzyme binds one given molecule, 1/s")
	off := fs.Float64("off", 1, "the chance in each second that a busy enzyme lets its molecule go, 1/s")
	cat := fs.Float64("cat", 1, "the chance in each second that a busy enzyme converts its molecule, 1/s")
	end := fs.Float64("end", 300, "the last time of the first box, s")
	k := fs.Float64("k", 2, "the constant K of the reaction that can go back")
	alone := fs.Float64("alone", 0.002, "the chance in each second that a molecule changes without an enzyme, in the reaction that can go back, 1/s")
	runs := fs.Int("runs", 200, "how many boxes for each mean")
	seed := fs.Uint64("seed", 1913, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if *enzymes < 1 || *enzymes > 100000 || *substrate < 1 || *substrate > 1000000 || *runs < 2 || !(*end > 0) || math.IsInf(*end, 0) || !(*k > 0) || !(*alone > 0) {
		return fmt.Errorf("want 1 to 100,000 enzymes, 1 to 1,000,000 molecules, two runs or more, and an end, a K and a chance alone above 0")
	}
	b := model.Box{Enzymes: *enzymes, Substrate: *substrate, On: *on, Off: *off, Cat: *cat}
	c, err := b.Start(stat.Rand(*seed, 0))
	if err != nil {
		return err
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P2/busy-enzymes -enzymes %d -substrate %d -on %g -off %g -cat %g -end %g -k %g -alone %g -runs %d -seed %d -out DIR",
		*enzymes, *substrate, *on, *off, *cat, *end, *k, *alone, *runs, *seed))
	if err != nil {
		return err
	}

	// One box, until the substrate runs out or the time ends.
	const points = 300
	times := make([]float64, points+1)
	for i := range times {
		times[i] = *end * float64(i) / points
	}
	smooth, err := b.Smooth(times)
	if err != nil {
		return err
	}
	var rows [][]float64
	for i, n := range c.Sample(times) {
		rows = append(rows, []float64{round(times[i], 6), float64(n[model.S]), float64(n[model.ES]), float64(n[model.P]), round(smooth[i][model.ES], 4), round(smooth[i][model.P], 3)})
	}
	if err := d.CSV("run.csv", []string{"t_s", "substrate", "busy", "product", "busy_smooth", "product_smooth"}, rows, 9); err != nil {
		return err
	}

	// The rate at the start for eight amounts of substrate, from an eighth of the constant of Michaelis to 16 times.
	// Each run converts 2 percent of the substrate, and there are enough runs for 5000 conversions, so the error is near 1 percent.
	rows = nil
	const part = 0.02
	fmt.Fprintln(w, "substrate   for each enzyme   converted per second   its error   formula")
	for i := -3; i <= 4; i++ {
		x := b
		x.Substrate = max(1, int(math.Round(b.Half()*math.Pow(2, float64(i)))))
		var s stat.Sample
		for r := range max(*runs, int(5000/(part*float64(x.Substrate)))) {
			v, err := x.Rate(part, stat.Rand(*seed, uint64(i+4)<<32+uint64(r)))
			if err != nil {
				return err
			}
			s.Add(v)
		}
		n := float64(x.Substrate)
		rows = append(rows, []float64{n, round(n/float64(*enzymes), 4), round(s.Mean(), 5), round(s.Err(), 5), round(x.Law(n), 5)})
		fmt.Fprintf(w, "%9d %17.1f %22.3f %11.3f %9.3f\n", x.Substrate, n/float64(*enzymes), s.Mean(), s.Err(), x.Law(n))
	}
	if err := d.CSV("rate.csv", []string{"substrate", "for_each_enzyme", "rate_per_s", "error_per_s", "law_per_s"}, rows, 9); err != nil {
		return err
	}

	// The reaction that can go back, with the enzymes and without them, until the slow one has come to its end.
	with := b
	with.K, with.Alone = *k, *alone
	without := with
	without.Enzymes = 0
	const marks = 100
	times = make([]float64, marks+1)
	for i := range times {
		times[i] = 10 / (*alone * (1 + 1 / *k)) * float64(i) / marks
	}
	var free [2][2][]stat.Sample // with or without; S or P; at each time
	for j, x := range []model.Box{with, without} {
		free[j] = [2][]stat.Sample{make([]stat.Sample, marks+1), make([]stat.Sample, marks+1)}
		for r := range *runs {
			c, err := x.Start(stat.Rand(*seed, uint64(20+j)<<32+uint64(r)))
			if err != nil {
				return err
			}
			for i, n := range c.Sample(times) {
				free[j][0][i].Add(float64(n[model.S]))
				free[j][1][i].Add(float64(n[model.P]))
			}
		}
	}
	rows = nil
	for i, t := range times {
		rows = append(rows, []float64{round(t, 4), round(free[0][0][i].Mean(), 3), round(free[0][1][i].Mean(), 3), round(free[1][0][i].Mean(), 3), round(free[1][1][i].Mean(), 3)})
	}
	if err := d.CSV("both-ways.csv", []string{"t_s", "substrate_with", "product_with", "substrate_without", "product_without"}, rows, 9); err != nil {
		return err
	}
	summary := map[string]any{"enzymes": *enzymes, "substrate": *substrate, "on_per_s": *on, "off_per_s": *off, "cat_per_s": *cat, "k": *k, "alone_per_s": *alone,
		"back_per_s": round(with.Back(), 8), "michaelis_molecules": round(b.Half(), 4), "largest_rate_per_s": round(*cat*float64(*enzymes), 4), "runs": *runs, "seed": *seed}
	for j, name := range []string{"with", "without"} {
		s, p := free[j][0][marks], free[j][1][marks]
		q := p.Mean() / s.Mean()
		// In one box S and P go against each other, so the parts of their errors add.
		e := q * (s.Err()/s.Mean() + p.Err()/p.Mean())
		summary["end_ratio_"+name], summary["end_ratio_"+name+"_error"] = round(q, 4), round(e, 4)
		fmt.Fprintf(w, "%s enzymes the reaction that can go back ends at P/S = %.3f +- %.3f, and K = %g\n", name, q, e, *k)
	}
	return d.JSON("summary.json", summary)
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
