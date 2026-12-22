// Command random-walk lets a crowd take steps by coin, on a line and in a column of heavy grains
// (docs/plan/volumes/P1.md, Chapter 1). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/P1/random-walk/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "random-walk:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("random-walk", flag.ContinueOnError)
	fs.SetOutput(w)
	steps := fs.Int("steps", 100, "steps of each walker on the line")
	walkers := fs.Int("walkers", 10000, "walkers on the line, and grains in the column")
	right := fs.Float64("right", 0.5, "the chance of a step to the right")
	radius := fs.Float64("radius", 0.212, "radius of a grain, um")
	excess := fs.Float64("excess", 0.2067, "how much denser a grain is than water, g/cm^3")
	temperature := fs.Float64("t", 20, "temperature of the column, °C")
	step := fs.Float64("step", 5, "height of one step in the column, um")
	long := fs.Int("long", 3000, "steps of each grain in the column")
	seed := fs.Uint64("seed", 1909, "the seed of the coins")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if *steps < 1 || *steps > 10000 || *long < 1 || *long > 100000 || *walkers < 2 || *walkers > 1000000 {
		return fmt.Errorf("want 1 to 10,000 steps, 2 to 1,000,000 walkers and 1 to 100,000 steps in the column")
	}
	if !(*radius > 0) || !(*excess > 0) || !(*step > 0) || !(*temperature > -273.15) || math.IsInf(*radius+*excess+*step+*temperature, 0) {
		return fmt.Errorf("want a radius, a density, a step and a temperature above zero")
	}
	line, err := model.NewWalk(*walkers, *right, stat.Rand(*seed, 1))
	if err != nil {
		return err
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P1/random-walk -steps %d -walkers %d -right %g -radius %g -excess %g -t %g -step %g -long %d -seed %d -out DIR",
		*steps, *walkers, *right, *radius, *excess, *temperature, *step, *long, *seed))
	if err != nil {
		return err
	}

	// The line. The first five walkers are followed one by one.
	five := min(5, *walkers)
	pathHead := []string{"step"}
	for i := range five {
		pathHead = append(pathHead, fmt.Sprintf("walker_%d", i+1))
	}
	var paths, spread [][]float64
	for n := 0; n <= *steps; n++ {
		if n > 0 {
			line.Step()
		}
		row := []float64{float64(n)}
		for i := range five {
			row = append(row, float64(line.Place[i]))
		}
		paths = append(paths, row)
		place, square := line.Mean()
		wantPlace, wantSquare := model.Law(n, *right)
		spread = append(spread, []float64{float64(n), round(place, 6), round(wantPlace, 6), round(square, 6), round(wantSquare, 6), round(math.Sqrt(square), 6)})
	}
	if err := d.CSV("paths.csv", pathHead, paths, 9); err != nil {
		return err
	}
	if err := d.CSV("spread.csv", []string{"steps", "mean_place", "mean_place_law", "mean_square", "mean_square_law", "root_mean_square"}, spread, 9); err != nil {
		return err
	}
	count := make([]int, 2**steps+1)
	for _, x := range line.Place {
		count[x+*steps]++
	}
	var places [][]float64
	for i, p := range model.Chances(*steps, *right) {
		if e := p * float64(*walkers); count[i] > 0 || e >= 0.01 {
			places = append(places, []float64{float64(i - *steps), float64(count[i]), round(e, 3)})
		}
	}
	if err := d.CSV("places.csv", []string{"place", "walkers", "law"}, places, 9); err != nil {
		return err
	}
	last := spread[len(spread)-1]
	fmt.Fprintf(w, "after %d steps: mean place %.3f (law %.3f), mean square %.2f (law %.2f), root %.2f\n", *steps, last[1], last[2], last[3], last[4], last[5])

	// The column. All grains start on the floor.
	g := model.Grain{Radius: *radius * 1e-6, Excess: *excess * 1000, T: *temperature + 273.15}
	height := g.Height() * 1e6
	column, err := model.NewColumn(*walkers, 0, *step/height, stat.Rand(*seed, 2))
	if err != nil {
		return err
	}
	for range *long {
		column.Step()
	}
	var levels [][]float64
	want := float64(*walkers) * (1 - column.Up)
	for i, n := range column.Count() {
		levels = append(levels, []float64{round(float64(i)**step, 6), float64(n), round(want, 2)})
		want *= column.Up
	}
	if err := d.CSV("column.csv", []string{"height_um", "grains", "law"}, levels, 9); err != nil {
		return err
	}
	half, e := column.Half()
	fmt.Fprintf(w, "the column is half as dense after %.1f +- %.1f um (law %.1f um)\n", half**step, e**step, height*math.Ln2)
	return d.JSON("summary.json", map[string]any{
		"steps": *steps, "walkers": *walkers, "right": *right, "seed": *seed,
		"mean_place": last[1], "mean_square": last[3], "mean_square_law": last[4],
		"radius_um": *radius, "excess_g_per_cm3": *excess, "t_C": *temperature, "step_um": *step, "long": *long,
		"half_height_um": round(half**step, 3), "half_height_error_um": round(e**step, 3), "half_height_law_um": round(height*math.Ln2, 3),
	})
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
