// Command spread-of-s draws many small samples from one bell curve and shows how far their standard deviations s scatter
// (docs/plan/volumes/F3.md, Chapter 3). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/F3/spread-of-s/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "spread-of-s:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("spread-of-s", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 3, "the readings in each sample, 2 to 100")
	samples := fs.Int("samples", 1000, "the number of samples")
	seed := fs.Uint64("seed", 1908, "the start of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	xs, err := model.Draw(*n, *samples, *seed)
	if err != nil {
		return err
	}
	l := model.Law{N: *n}
	const bins, wide = 80, 0.05
	var s stat.Sample
	low, half := 0, 0
	count := make([]int, bins)
	for _, x := range xs {
		s.Add(x.S)
		if x.S < 1 {
			low++
		}
		if x.S < 0.5 {
			half++
		}
		count[min(int(x.S/wide), bins-1)]++
	}
	part := func(k int) float64 { return float64(k) / float64(*samples) }
	fmt.Fprintf(w, "%d samples of %d readings; the true standard deviation is 1\n", *samples, *n)
	fmt.Fprintf(w, "%-34s%10s%10s\n", "", "found", "exact")
	fmt.Fprintf(w, "%-34s%10.3f%10.3f\n", "mean of s", s.Mean(), l.Mean())
	if *samples > 1 {
		fmt.Fprintf(w, "%-34s%10.3f%10.3f\n", "scatter of s", s.SD(), l.SD())
	}
	fmt.Fprintf(w, "%-34s%10.3f%10.3f\n", "part of the samples below 1", part(low), l.Below(1))
	fmt.Fprintf(w, "%-34s%10.3f%10.3f\n", "part of the samples below 0.5", part(half), l.Below(0.5))
	fmt.Fprintf(w, "%-34s%10.3f%10.3f\n", "scatter of s as a part of its mean", l.Rule(), l.SD()/l.Mean())
	fmt.Fprintln(w, "In the last line the first number is the short formula, 1/sqrt(2(N - 1)).")
	if *dir == "" {
		return nil
	}
	rows := make([][]float64, bins)
	for i := range rows {
		a, b := l.Below(float64(i)*wide), l.Below(float64(i+1)*wide)
		if i == bins-1 {
			b = 1
		}
		rows[i] = []float64{float64(i) * wide, float64(count[i]), float64(*samples) * (b - a)}
	}
	d, err := out.New(*dir, strings.Replace("go run ./F3/spread-of-s "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("bars.csv", []string{"s_from", "samples", "samples_by_the_law"}, rows, 6)
}
