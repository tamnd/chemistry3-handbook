// Command pour measures 100 mL of water again and again with a tool that leans and an eye and a hand that slip
// (docs/plan/volumes/F2.md, Chapter 4). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/F2/pour/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "pour:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("pour", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 10, "the pours in one test, 2 to 1000")
	slip := fs.Float64("slip", 2.7, "the scatter of one stroke in mL, from the eye and the hand")
	line := fs.Float64("line", -2.4, "how much one stroke is wrong each time in mL, from the line of the tool")
	strokes := fs.Int("strokes", 1, "the strokes that make one pour of 100 mL")
	tests := fs.Int("tests", 1000, "how often the whole test is repeated")
	seed := fs.Uint64("seed", 1959, "the start of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	tool := model.Tool{Strokes: *strokes, Slip: *slip, Line: *line}
	ts, err := tool.Run(*n, *tests, *seed)
	if err != nil {
		return err
	}
	var means, sq stat.Sample
	caught := 0
	rows := make([][]float64, len(ts))
	for i, t := range ts {
		means.Add(t.Mean)
		sq.Add(t.S * t.S)
		c := 0.0
		if t.Catches(*n) {
			caught++
			c = 1
		}
		rows[i] = []float64{t.Mean, t.S, c}
	}
	fmt.Fprintf(w, "%d tests of %d pours, each pour 100 mL in %d stroke(s)\n", *tests, *n, *strokes)
	fmt.Fprintf(w, "%-38s%10s%10s\n", "", "found", "exact")
	fmt.Fprintf(w, "%-38s%10.2f%10.2f\n", "middle of the means, mL", means.Mean(), model.Wanted+tool.Lean())
	fmt.Fprintf(w, "%-38s%10.3f%10.3f\n", "scatter of one pour, mL", math.Sqrt(sq.Mean()), tool.One())
	if *tests > 1 {
		fmt.Fprintf(w, "%-38s%10.3f%10.3f\n", fmt.Sprintf("scatter of the mean of %d, mL", *n), means.SD(), tool.OfMean(*n))
	}
	fmt.Fprintf(w, "%-38s%10.3f%10.3f\n", "part of the tests that catch the tool", float64(caught)/float64(*tests), tool.Catches(*n))
	fmt.Fprintln(w, "A test catches the tool when its mean is 3 or more of its own errors away from 100 mL.")
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.Replace("go run ./F2/pour "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("tests.csv", []string{"mean_mL", "s_mL", "caught"}, rows, 6)
}
