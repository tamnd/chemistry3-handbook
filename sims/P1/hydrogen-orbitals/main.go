// Command hydrogen-orbitals finds the levels of one electron round a nucleus, the radial graph of one orbital and dots
// drawn from its density (docs/plan/volumes/P1.md, Chapter 6). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strconv"

	"github.com/tamnd/chemistry3-handbook/sims/P1/hydrogen-orbitals/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

// The CODATA values of 2022: the Bohr radius in pm, the Hartree energy in eV, and the mass of the proton in masses of the
// electron.
const (
	bohr    = 52.9177210544
	hartree = 27.211386245981
	proton  = 1836.152673426
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "hydrogen-orbitals:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("hydrogen-orbitals", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 1, "the number n of the orbital, 1 to 10")
	l := fs.Int("l", 0, "the number l of the orbital, 0 to n - 1")
	m := fs.Int("m", 0, "the number m of the orbital, -l to l; for l = 1 the numbers 1, -1 and 0 are px, py and pz")
	charge := fs.Float64("charge", 1, "the charge of the nucleus, in elementary charges")
	mass := fs.Float64("mass", proton, "the mass of the nucleus, in masses of the electron; 0 for a nucleus that cannot move")
	soft := fs.Float64("soft", 0, "the size of a soft centre in place of the nucleus, pm")
	top := fs.Int("top", 4, "the largest n in the table of levels, 1 to 10")
	points := fs.Int("points", 4000, "the points of the grid")
	count := fs.Int("dots", 1000, "how many dots to draw")
	seed := fs.Uint64("seed", 1926, "the seed of the dots")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if !(*mass >= 0) || math.IsInf(*mass, 0) || *top < 1 || *top > 10 || *count < 0 || *count > 1000000 {
		return fmt.Errorf("want a mass of 0 or more, a top level from 1 to 10 and 0 to 1,000,000 dots")
	}
	// The electron and the nucleus move round their common centre. One mass, the reduced one, takes the place of both.
	reduced := 1.0
	if *mass > 0 {
		reduced = *mass / (*mass + 1)
	}
	pm, ev := bohr/reduced, hartree*reduced
	well := model.Well{Charge: *charge, Soft: *soft / pm}
	o, err := well.Solve(*n, *l, *points)
	if err != nil {
		return err
	}
	dots, err := o.Dots(*m, *count, stat.Rand(*seed, 1))
	if err != nil {
		return err
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P1/hydrogen-orbitals -n %d -l %d -m %d -charge %g -mass %.13g -soft %g -top %d -points %d -dots %d -seed %d -out DIR",
		*n, *l, *m, *charge, *mass, *soft, *top, *points, *count, *seed))
	if err != nil {
		return err
	}

	var levels [][]float64
	fmt.Fprintln(w, "orbital   energy (eV)   nodes   most common distance (pm)   mean distance (pm)")
	for i := 1; i <= *top; i++ {
		for j := range i {
			x, err := well.Solve(i, j, *points)
			if err != nil {
				return err
			}
			levels = append(levels, []float64{float64(i), float64(j), figures(x.Energy * ev), float64(x.Nodes()), figures(x.Peak() * pm), figures(x.Mean() * pm)})
			fmt.Fprintf(w, "%-7s %13.4f %7d %27.2f %20.2f\n", name(i, j), x.Energy*ev, x.Nodes(), x.Peak()*pm, x.Mean()*pm)
		}
	}
	if err := d.CSV("levels.csv", []string{"n", "l", "energy_ev", "nodes", "peak_pm", "mean_pm"}, levels, 9); err != nil {
		return err
	}

	// The graph goes to the sphere that holds all but one part in 10,000.
	end := o.Distance(0.9999)
	const steps = 400
	var rows [][]float64
	for i := range steps + 1 {
		r := end * float64(i) / steps
		u, in := o.At(r)
		rows = append(rows, []float64{figures(r * pm), round(u/math.Sqrt(pm), 7), round(u*u/pm, 8), round(in, 6)})
	}
	if err := d.CSV("radial.csv", []string{"r_pm", "u", "chance_per_pm", "inside"}, rows, 9); err != nil {
		return err
	}
	rows = nil
	for _, x := range dots {
		rows = append(rows, []float64{round(x.X*pm, 2), round(x.Y*pm, 2), round(x.Z*pm, 2), float64(x.Sign)})
	}
	if err := d.CSV("dots.csv", []string{"x_pm", "y_pm", "z_pm", "sign"}, rows, 9); err != nil {
		return err
	}
	_, inside := o.At(bohr / pm)
	fmt.Fprintf(w, "%s: %.1f percent is inside %.2f pm, and 90 percent inside %.1f pm\n", name(*n, *l), 100*inside, bohr, o.Distance(0.9)*pm)
	return d.JSON("summary.json", map[string]any{
		"orbital": name(*n, *l), "m": *m, "charge": *charge, "nucleus_mass": *mass, "soft_pm": *soft, "seed": *seed, "dots": *count,
		"energy_ev": figures(o.Energy * ev), "nodes": o.Nodes(), "peak_pm": figures(o.Peak() * pm), "mean_pm": figures(o.Mean() * pm),
		"inside_bohr_radius": round(inside, 5), "half_inside_pm": figures(o.Distance(0.5) * pm), "ninety_inside_pm": figures(o.Distance(0.9) * pm),
	})
}

// name writes 2p for n = 2 and l = 1.
func name(n, l int) string { return strconv.Itoa(n) + string("spdfghiklm"[l]) }

// figures keeps six figures, so that the files are the same on every machine.
func figures(x float64) float64 {
	y, _ := strconv.ParseFloat(strconv.FormatFloat(x, 'g', 6, 64), 64)
	return y
}

// round keeps some decimals.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
