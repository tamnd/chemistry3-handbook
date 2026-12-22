// Command electron-pairs lets points on a sphere push each other away until they rest (docs/plan/volumes/P1.md,
// Chapter 11). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"

	"github.com/tamnd/chemistry3-handbook/sims/P1/electron-pairs/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "electron-pairs:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("electron-pairs", flag.ContinueOnError)
	fs.SetOutput(w)
	n := fs.Int("n", 4, "the number of points")
	strong := fs.Float64("strong", 1, "the push of the first point; the others push with 1")
	tries := fs.Int("tries", 10, "how many times to start from new random places; the lowest energy wins")
	seed := fs.Uint64("seed", 1957, "the seed of the random places")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if *n < 2 || *n > 100 || *tries < 1 || *tries > 1000 {
		return fmt.Errorf("want 2 to 100 points and 1 to 1000 tries")
	}
	push := make([]float64, *n)
	for i := range push {
		push[i] = 1
	}
	push[0] = *strong

	var best *model.Set
	var path [][]float64 // step, energy and largest force of the first try
	same := 0
	for try := range *tries {
		s, err := model.New(push, stat.Rand(*seed, uint64(try)))
		if err != nil {
			return err
		}
		if try == 0 {
			for i := range 101 {
				path = append(path, []float64{float64(i), round(s.Energy, 5), round(s.Force(), 5)})
				s.Step()
			}
		}
		if !s.Rest(1e-7, 200000) {
			return fmt.Errorf("the points of try %d do not come to rest", try+1)
		}
		switch {
		case best == nil || s.Energy < best.Energy-1e-6:
			best, same = s, 1
		case s.Energy < best.Energy+1e-6:
			same++
		}
	}
	best.Turn()

	d, err := out.New(*dir, fmt.Sprintf("go run ./P1/electron-pairs -n %d -strong %g -tries %d -seed %d -out DIR", *n, *strong, *tries, *seed))
	if err != nil {
		return err
	}
	var places, angles [][]float64
	least, most := 180.0, 0.0
	for i, a := range best.At {
		places = append(places, []float64{float64(i + 1), push[i], round(a[0], 4), round(a[1], 4), round(a[2], 4)})
		for j := i + 1; j < *n; j++ {
			x := model.Angle(a, best.At[j])
			least, most = min(least, x), max(most, x)
			angles = append(angles, []float64{float64(i + 1), float64(j + 1), round(x, 3)})
		}
	}
	if err := d.CSV("places.csv", []string{"point", "push", "x", "y", "z"}, places, 6); err != nil {
		return err
	}
	if err := d.CSV("angles.csv", []string{"point_1", "point_2", "angle_deg"}, angles, 6); err != nil {
		return err
	}
	if err := d.CSV("path.csv", []string{"step", "energy", "largest_force"}, path, 7); err != nil {
		return err
	}
	fmt.Fprintf(w, "energy %.4f, reached by %d of %d tries\n", best.Energy, same, *tries)
	if *n <= 6 {
		fmt.Fprintln(w, "points   angle (degrees)")
		for _, a := range angles {
			fmt.Fprintf(w, "%2.0f %2.0f    %7.3f\n", a[0], a[1], a[2])
		}
	} else {
		fmt.Fprintf(w, "the angles go from %.3f to %.3f degrees\n", least, most)
	}
	return d.JSON("summary.json", map[string]any{
		"points": *n, "strong": *strong, "seed": *seed, "tries": *tries, "tries_with_this_energy": same,
		"energy": round(best.Energy, 6), "smallest_angle_deg": round(least, 3), "largest_angle_deg": round(most, 3),
	})
}

// round keeps some decimals, so that the files are the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
