// Command fitline repeats one calibration again and again: the same true line, new errors, and each time the best line. It
// shows how the slopes scatter (docs/plan/volumes/F3.md, Chapter 9). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/F3/fitline/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "fitline:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("fitline", flag.ContinueOnError)
	fs.SetOutput(w)
	xs := fs.String("x", "42,56,83,111,167", "the places of the points, with commas between them")
	a := fs.Float64("a", -7, "the constant of the true line")
	b := fs.Float64("b", 1.45, "the slope of the true line")
	u := fs.Float64("u", 8.6, "the scatter of one point")
	lines := fs.Int("lines", 1000, "how often the calibration is repeated")
	seed := fs.Uint64("seed", 9, "the start of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	world := model.World{A: *a, B: *b, U: *u}
	for _, s := range strings.Split(*xs, ",") {
		x, err := strconv.ParseFloat(strings.TrimSpace(s), 64)
		if err != nil {
			return fmt.Errorf("%q in -x is not a number", s)
		}
		world.X = append(world.X, x)
	}
	ls, err := world.Draw(*lines, *seed)
	if err != nil {
		return err
	}
	t95 := world.T95()
	var slopes, constants stat.Sample
	one, wide := 0, 0
	rows := make([][]float64, len(ls))
	for i, l := range ls {
		slopes.Add(l.B)
		constants.Add(l.A)
		if math.Abs(l.B-*b) <= l.ErrB {
			one++
		}
		if math.Abs(l.B-*b) <= t95*l.ErrB {
			wide++
		}
		rows[i] = []float64{l.A, l.ErrA, l.B, l.ErrB}
	}
	part := func(k int) float64 { return float64(k) / float64(*lines) }
	fmt.Fprintf(w, "%d best lines, each through %d new points; the true line is y = %g + %g x\n", *lines, len(world.X), *a, *b)
	fmt.Fprintf(w, "%-38s%12s%12s\n", "", "found", "exact")
	if *lines > 1 {
		fmt.Fprintf(w, "%-38s%12.4g%12.4g\n", "scatter of the slopes", slopes.SD(), world.SlopeSD())
		fmt.Fprintf(w, "%-38s%12.4g%12.4g\n", "scatter of the constants", constants.SD(), world.ConstantSD())
	}
	fmt.Fprintf(w, "%-38s%12.3f%12.3f\n", "true slope within u_B", part(one), world.Holds(1))
	fmt.Fprintf(w, "%-38s%12.3f%12.3f\n", fmt.Sprintf("true slope within %.2f u_B", t95), part(wide), world.Holds(t95))
	fmt.Fprintln(w, "Each line finds its own u_B from its residuals.")
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.Replace("go run ./F3/fitline "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("lines.csv", []string{"A", "u_A", "B", "u_B"}, rows, 6)
}
