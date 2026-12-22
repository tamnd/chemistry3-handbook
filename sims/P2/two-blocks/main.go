// Command two-blocks lets two solids share energy packets at random and compares the splits with the exact numbers of
// ways (docs/plan/volumes/P2.md, Chapter 4). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/P2/two-blocks/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "two-blocks:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("two-blocks", flag.ContinueOnError)
	fs.SetOutput(w)
	a := fs.Int("a", 25, "places of solid A")
	b := fs.Int("b", 25, "places of solid B")
	qa := fs.Int("qa", 40, "packets in solid A at the start")
	qb := fs.Int("qb", 10, "packets in solid B at the start")
	show := fs.Int("show", 1000, "steps of trace.csv")
	steps := fs.Int("steps", 20000, "steps that each run counts for histogram.csv, after its first steps")
	runs := fs.Int("runs", 100, "runs for histogram.csv")
	seed := fs.Uint64("seed", 1877, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if *show < 10 || *steps < 1 || *runs < 3 {
		return fmt.Errorf("want ten steps to show or more, one step to count or more, and three runs or more")
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P2/two-blocks -a %d -b %d -qa %d -qb %d -show %d -steps %d -runs %d -seed %d -out DIR",
		*a, *b, *qa, *qb, *show, *steps, *runs, *seed))
	if err != nil {
		return err
	}

	// Three runs from the start, and the places of the first one before and after.
	const traces = 3
	var s [traces]*model.Blocks
	for i := range s {
		if s[i], err = model.New(*a, *b, *qa, *qb, *seed, uint64(i+1)); err != nil {
			return err
		}
	}
	before := append([]int(nil), s[0].N...)
	var rows [][]float64
	for t := range *show + 1 {
		if t > 0 {
			for i := range s {
				s[i].Step()
			}
		}
		rows = append(rows, []float64{float64(t), float64(s[0].QA), float64(s[1].QA), float64(s[2].QA)})
	}
	if err := d.CSV("trace.csv", []string{"step", "packets_a_1", "packets_a_2", "packets_a_3"}, rows, 6); err != nil {
		return err
	}
	rows = nil
	for i, n := range before {
		solid := 0.0
		if i >= *a {
			solid = 1
		}
		rows = append(rows, []float64{solid, float64(n), float64(s[0].N[i])})
	}
	if err := d.CSV("places.csv", []string{"solid", "before", "after"}, rows, 6); err != nil {
		return err
	}

	// Many runs that forget their start first, against the exact shares.
	q := *qa + *qb
	wait := 20 * (*a + *b)
	sums := make([]stat.Sample, q+1)
	var mean stat.Sample
	for r := range *runs {
		m, err := model.New(*a, *b, *qa, *qb, *seed, uint64(100+r))
		if err != nil {
			return err
		}
		m.Run(wait)
		count := make([]int, q+1)
		for range *steps {
			m.Step()
			count[m.QA]++
		}
		x := 0.0
		for k, n := range count {
			part := float64(n) / float64(*steps)
			sums[k].Add(part)
			x += float64(float64(k) * part)
		}
		mean.Add(x)
	}
	exact := model.Shares(*a, *b, q)
	rows = nil
	want, square, near := 0.0, 0.0, 0.0
	for k, x := range exact {
		rows = append(rows, []float64{float64(k), round(sums[k].Mean(), 7), round(x, 7)})
		want += float64(float64(k) * x)
		square += float64(float64(k*k) * x)
	}
	for k, x := range exact {
		if math.Abs(float64(k)-want) <= 5.000001 {
			near += x
		}
	}
	if err := d.CSV("histogram.csv", []string{"packets_a", "share_of_steps", "share_of_ways"}, rows, 6); err != nil {
		return err
	}
	sd := math.Sqrt(square - float64(want*want))
	fmt.Fprintf(w, "%d + %d places, %d packets: %.2f packets in solid A on average (standard error %.2f); the count of the ways gives %.2f, with the spread %.2f\n",
		*a, *b, q, mean.Mean(), mean.Err(), want, sd)
	return d.JSON("summary.json", map[string]any{
		"places_a": *a, "places_b": *b, "packets": q, "packets_a_start": *qa, "runs": *runs, "steps": *steps, "seed": *seed,
		"mean_a": round(mean.Mean(), 4), "mean_a_error": round(mean.Err(), 4), "mean_a_ways": round(want, 6), "sd_a_ways": round(sd, 6),
		"share_within_5": round(near, 6),
	})
}

// round keeps some decimals, so that a value near zero is the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
