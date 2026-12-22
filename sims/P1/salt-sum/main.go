// Command salt-sum adds up the pull and the push of all the ions of a crystal on one of them, in cubes and in balls
// (docs/plan/volumes/P1.md, Chapter 9). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "salt-sum:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("salt-sum", flag.ContinueOnError)
	fs.SetOutput(w)
	name := fs.String("lattice", "salt", "the pattern of the ions: salt or caesium")
	cubes := fs.Int("cubes", 10, "half width of the largest cube, in steps")
	balls := fs.Float64("balls", 8, "radius of the largest ball, in nearest distances")
	z := fs.Int("charge", 1, "charges on each ion")
	d := fs.Float64("distance", 282.0, "distance of two neighbours, pm")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	l, ok := Lattices[*name]
	switch {
	case *dir == "":
		return fmt.Errorf("give the output folder with -out")
	case !ok:
		return fmt.Errorf("want the lattice salt or caesium, not %q", *name)
	case *cubes < 2 || *cubes > 200 || !(*balls >= 1 && *balls <= 100):
		return fmt.Errorf("want cubes of 2 to 200 steps and balls of 1 to 100 distances")
	}
	if _, err := Energy(1, *z, *d); err != nil {
		return err
	}
	o, err := out.New(*dir, fmt.Sprintf("go run ./P1/salt-sum -lattice %s -cubes %d -balls %g -charge %d -distance %g -out DIR", *name, *cubes, *balls, *z, *d))
	if err != nil {
		return err
	}

	var rows [][]float64
	var last, before float64
	fmt.Fprintln(w, "half width   ions in the cube   sum")
	for k := 1; k <= *cubes; k++ {
		p := l.Cube(k)
		before, last = last, p.Sum
		fmt.Fprintf(w, "%10d   %16.0f   %.4f\n", k, p.Ions, p.Sum)
		rows = append(rows, []float64{float64(k), p.Ions, round(p.Charge, 9), round(p.Sum, 8)})
	}
	if err := o.CSV("cubes.csv", []string{"half_width_steps", "ions", "charge", "sum"}, rows, 10); err != nil {
		return err
	}
	rows = nil
	low, high := math.Inf(1), math.Inf(-1)
	for _, s := range l.Balls(*balls) {
		low, high = min(low, s.Sum), max(high, s.Sum)
		rows = append(rows, []float64{round(s.R, 6), s.Ions, s.Charge, round(s.Sum, 6)})
	}
	if err := o.CSV("balls.csv", []string{"radius_distances", "ions", "charge", "sum"}, rows, 10); err != nil {
		return err
	}

	mean := (before + last) / 2
	energy, _ := Energy(mean, *z, *d) // the flags are good, as the check above says
	fmt.Fprintf(w, "mean of the last two cubes: %.5f\n", mean)
	fmt.Fprintf(w, "balls: from %.1f to %.1f, and no end\n", low, high)
	fmt.Fprintf(w, "one mole of the salt pays %.0f kJ/mol, if the ions are points\n", energy)
	return o.JSON("summary.json", map[string]any{
		"lattice": *name, "last_cube": round(last, 6), "mean_of_two_cubes": round(mean, 6),
		"balls_lowest": round(low, 4), "balls_highest": round(high, 4), "charge": *z, "distance_pm": *d, "energy_kJ_per_mol": round(energy, 2),
	})
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
