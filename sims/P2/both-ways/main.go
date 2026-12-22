// Command both-ways follows molecules that change from A to B and back, one by one (docs/plan/volumes/P2.md, Chapter 5).
// README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/P2/both-ways/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "both-ways:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("both-ways", flag.ContinueOnError)
	fs.SetOutput(w)
	list := fs.String("n", "100,10000", "the numbers of molecules, one box for each")
	kf := fs.Float64("kf", 0.2, "the chance in each second that an A turns into B, 1/s")
	kb := fs.Float64("kb", 0.1, "the chance in each second that a B turns into A, 1/s")
	start := fs.Float64("start", 0, "the part that is B at the start, 0 to 1")
	end := fs.Float64("end", 60, "the last time, s")
	runs := fs.Int("runs", 500, "how many boxes of each size to run for the mean and the variance")
	seed := fs.Uint64("seed", 1864, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if !(*start >= 0 && *start <= 1) || !(*end > 0) || math.IsInf(*end, 0) || *runs < 2 {
		return fmt.Errorf("want a start from 0 to 1, an end after 0 and two runs or more")
	}
	var sizes []int
	for _, s := range strings.Split(*list, ",") {
		n, err := strconv.Atoi(s)
		if err != nil || n < 1 || n > 1000000 {
			return fmt.Errorf("-n %s: want whole numbers from 1 to 1000000, as 100,10000", *list)
		}
		sizes = append(sizes, n)
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P2/both-ways -n %s -kf %g -kb %g -start %g -end %g -runs %d -seed %d -out DIR",
		*list, *kf, *kb, *start, *end, *runs, *seed))
	if err != nil {
		return err
	}

	const points = 300
	head := []string{"t_s", "law"}
	rows := make([][]float64, points+1)
	var boxes []map[string]any
	fmt.Fprintln(w, "molecules   mean of B/A   its error   variance of B   binomial law")
	for k, n := range sizes {
		b := model.Box{Kf: *kf, Kb: *kb, B: int(math.Round(*start * float64(n)))}
		b.A = n - b.B

		// One box, followed in time: the part that is B, and the changes in each of 20 equal times.
		c, err := b.Start(stat.Rand(*seed, uint64(k)<<32))
		if err != nil {
			return err
		}
		head = append(head, fmt.Sprintf("part_b_%d", n))
		var changes [][]float64
		var count [2]int
		for i := range points + 1 {
			t := *end * float64(i) / points
			for {
				step := c.Next(t)
				if step < 0 {
					break
				}
				count[step]++
			}
			if k == 0 {
				p, q := b.Chance(t)
				rows[i] = []float64{round(t, 6), round(p*(1-*start)+q**start, 6)}
			}
			rows[i] = append(rows[i], round(float64(c.N[model.B])/float64(n), 6))
			if i > 0 && i%(points/20) == 0 {
				long := *end / 20
				changes = append(changes, []float64{round(t-long/2, 6), round(float64(count[model.Forward])/long, 4), round(float64(count[model.Backward])/long, 4)})
				count = [2]int{}
			}
		}
		if err := d.CSV(fmt.Sprintf("changes-%d.csv", n), []string{"t_s", "forward_per_s", "backward_per_s"}, changes, 9); err != nil {
			return err
		}

		// Many boxes, read at the end.
		var s stat.Sample
		for r := range *runs {
			c, err := b.Start(stat.Rand(*seed, uint64(k)<<32+uint64(r)+1))
			if err != nil {
				return err
			}
			for c.Next(*end) >= 0 {
			}
			s.Add(float64(c.N[model.B]))
		}
		mean, variance := b.Law(*end)
		box := map[string]any{
			"molecules": n, "mean_b": round(s.Mean(), 5), "mean_b_law": round(mean, 5), "mean_b_error": round(s.Err(), 5),
			"variance_b": round(s.Var(), 5), "variance_b_law": round(variance, 5), "relative_spread": round(s.SD()/float64(n), 6),
		}
		if a := float64(n) - s.Mean(); a > 0 {
			box["ratio"] = round(s.Mean()/a, 5)
			box["ratio_error"] = round(float64(n)/(a*a)*s.Err(), 5)
			fmt.Fprintf(w, "%9d   %11.4f   %9.4f   %13.2f   %12.2f\n", n, box["ratio"], box["ratio_error"], s.Var(), variance)
		}
		boxes = append(boxes, box)
	}
	if err := d.CSV("run.csv", head, rows, 9); err != nil {
		return err
	}
	summary := map[string]any{"kf_per_s": *kf, "kb_per_s": *kb, "start_b": *start, "end_s": *end, "runs": *runs, "seed": *seed, "boxes": boxes}
	if *kb > 0 {
		summary["kf_over_kb"] = round(*kf / *kb, 6)
		fmt.Fprintf(w, "kf/kb = %.4f\n", *kf / *kb)
	}
	return d.JSON("summary.json", summary)
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
