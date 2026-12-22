// Command scatter lets many people take N readings of one thing each, and shows how far their means scatter and how often
// the true value lies in the interval that each of them gives (docs/plan/volumes/F3.md, Chapters 3 and 7). README.md
// says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/F3/scatter/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "scatter:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("scatter", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 4, "the readings of each person, 2 to 1000")
	people := fs.Int("people", 1000, "the number of people")
	push := fs.Float64("push", 0, "the scatter of a push that all readings of one person share; one reading scatters by 1")
	seed := fs.Uint64("seed", 1998, "the start of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	rs, err := model.Draw(*n, *people, *push, *seed)
	if err != nil {
		return err
	}
	l := model.Law{N: *n, Push: *push}
	t95 := l.T95()
	var means stat.Sample
	one, wide := 0, 0
	rows := make([][]float64, len(rs))
	for i, r := range rs {
		means.Add(r.Mean)
		in := [2]float64{}
		if r.Holds(1, *n) {
			one++
			in[0] = 1
		}
		if r.Holds(t95, *n) {
			wide++
			in[1] = 1
		}
		rows[i] = []float64{r.Mean, r.S, in[0], in[1]}
	}
	part := func(k int) float64 { return float64(k) / float64(*people) }
	fmt.Fprintf(w, "%d people take %d readings each; one reading scatters by 1\n", *people, *n)
	if *push > 0 {
		fmt.Fprintf(w, "all readings of one person share a push, which scatters by %g\n", *push)
	}
	fmt.Fprintf(w, "%-44s%10s%10s\n", "", "found", "exact")
	if *people > 1 {
		fmt.Fprintf(w, "%-44s%10.4f%10.4f\n", "scatter of the means", means.SD(), l.SD())
	}
	fmt.Fprintf(w, "%-44s%10.3f%10.3f\n", "true value within s/sqrt(N) of the mean", part(one), l.Holds(1))
	fmt.Fprintf(w, "%-44s%10.3f%10.3f\n", fmt.Sprintf("true value within %.2f s/sqrt(N) of the mean", t95), part(wide), l.Holds(t95))
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.Replace("go run ./F3/scatter "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("people.csv", []string{"mean", "s", "holds_1", "holds_95"}, rows, 6)
}
