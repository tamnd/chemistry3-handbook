// Command gas-box counts the hits of a crowd of molecules on a wall and gets the laws of a gas from them
// (docs/plan/volumes/P1.md, Chapter 13). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"sync"

	"github.com/tamnd/chemistry3-handbook/sims/P1/gas-box/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "gas-box:", err)
		os.Exit(1)
	}
}

// The small box has 40 molecules, and its slice of gas is at 1 bar and 300 K. The runs that measure
// use a box that is 10 times as high, so that more hits come in the same time.
const (
	small  = 40
	length = 24.0 // nm
	height = 20.0 // nm
	big    = 10
)

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("gas-box", flag.ContinueOnError)
	fs.SetOutput(w)
	ps := fs.Float64("ps", 20000, "the time of each run that measures, ps")
	radius := fs.Float64("radius", model.Radius, "radius of a molecule, nm")
	mass := fs.Float64("mass", model.Mass, "mass of a molecule, u")
	seed := fs.Uint64("seed", 1662, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *dir == "" {
		return fmt.Errorf("give the output folder with -out")
	}
	if !(*ps >= 1000 && *ps <= 1e6) {
		return fmt.Errorf("want a time from 1000 to 1000000 ps")
	}
	g := model.Gas{N: small, L: length, H: height, Radius: *radius, Mass: *mass, T: 300}
	if _, err := g.Box(*seed, 0); err != nil {
		return err
	}
	d, err := out.New(*dir, fmt.Sprintf("go run ./P1/gas-box -ps %g -radius %g -mass %g -seed %d -out DIR", *ps, *radius, *mass, *seed))
	if err != nil {
		return err
	}
	for _, f := range []func(*out.Dir, io.Writer, model.Gas, float64, uint64) error{walls, sizes, times, speeds} {
		if err := f(d, w, g, *ps, *seed); err != nil {
			return err
		}
	}
	return d.JSON("summary.json", map[string]any{
		"molecules": g.N, "length_nm": g.L, "height_nm": g.H, "depth_nm": model.Depth, "radius_nm": *radius, "mass_u": *mass,
		"seed": *seed, "time_ps": *ps, "law_bar": round(g.Law(), 5),
	})
}

// larger is the gas in a box with big times the height and as many more molecules.
func larger(g model.Gas) model.Gas {
	g.N *= big
	g.H *= big
	return g
}

func read(gases []model.Gas, ps float64, seed, first uint64) ([]model.Reading, error) {
	r, errs := make([]model.Reading, len(gases)), make([]error, len(gases))
	var wg sync.WaitGroup
	for i, g := range gases {
		wg.Go(func() { r[i], errs[i] = g.Read(ps, seed, first+uint64(i)) })
	}
	wg.Wait()
	for _, err := range errs {
		if err != nil {
			return nil, err
		}
	}
	return r, nil
}

// walls writes the readings of the wall for three changes: another length at 300 K, another temperature in the same box,
// and another temperature with the length that keeps the pressure of the law.
func walls(d *out.Dir, w io.Writer, g model.Gas, ps float64, seed uint64) error {
	g = larger(g)
	var gases []model.Gas
	var kind []float64
	for _, f := range []float64{0.25, 1. / 3, 0.5, 0.75, 1, 1.5, 2} {
		c := g
		c.L *= f
		gases, kind = append(gases, c), append(kind, 0)
	}
	for _, T := range []float64{200, 300, 450, 600, 900} {
		c := g
		c.T = T
		gases, kind = append(gases, c), append(kind, 1)
	}
	for _, T := range []float64{200, 300, 450, 600, 900} {
		c := g
		c.T = T
		c.L *= T / g.T
		gases, kind = append(gases, c), append(kind, 2)
	}
	r, err := read(gases, ps, seed, 100)
	if err != nil {
		return err
	}
	var rows [][]float64
	for i, c := range gases {
		// The rate is for the wall of the small box.
		rows = append(rows, []float64{kind[i], c.L, c.T, 1000 * r[i].Rate / big, 1000 * r[i].ErrR / big, r[i].Push, r[i].ErrP, r[i].Bar, r[i].ErrBar, c.Law(), c.Size()})
		fmt.Fprintf(w, "%5.1f nm, %3g K: %6.1f hits in 1 ns, push %.2f u nm/ps, %.4f +- %.4f bar, law %.4f\n", c.L, c.T, 1000*r[i].Rate/big, r[i].Push, r[i].Bar, r[i].ErrBar, c.Law())
	}
	return d.CSV("walls.csv", []string{"kind", "length_nm", "T_K", "hits_per_ns", "hits_error", "push_u_nm_ps", "push_error", "pressure_bar", "pressure_error", "law_bar", "size_factor"}, rows, 6)
}

// sizes writes the pressure over that of the law for larger molecules in the same box.
func sizes(d *out.Dir, w io.Writer, g model.Gas, ps float64, seed uint64) error {
	g = larger(g)
	var gases []model.Gas
	for _, r := range []float64{0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 1} {
		g.Radius = r
		gases = append(gases, g)
	}
	r, err := read(gases, ps, seed, 200)
	if err != nil {
		return err
	}
	var rows [][]float64
	for i, c := range gases {
		rows = append(rows, []float64{c.Radius, c.Cover(), r[i].Ratio, r[i].ErrRa, c.Size()})
		fmt.Fprintf(w, "radius %.2f nm, cover %.4f: %.4f +- %.4f of the law, theory %.4f\n", c.Radius, c.Cover(), r[i].Ratio, r[i].ErrRa, c.Size())
	}
	return d.CSV("sizes.csv", []string{"radius_nm", "cover", "pressure_over_law", "error", "theory"}, rows, 6)
}

// times writes the pressure of one small box, read again and again for a short time and for longer times.
func times(d *out.Dir, w io.Writer, g model.Gas, _ float64, seed uint64) error {
	var rows [][]float64
	for k, each := range []float64{10, 100, 1000, 10000} {
		b, err := g.Box(seed, 1)
		if err != nil {
			return err
		}
		var s stat.Sample
		for i := range 40 {
			sum := 0.0
			for _, h := range model.Hits(b, each*float64(i+1)) {
				sum += h.Push
			}
			p := sum / each / (g.H * model.Depth) * model.Bar
			s.Add(p)
			rows = append(rows, []float64{float64(k), each, float64(i + 1), round(p, 5)})
		}
		fmt.Fprintf(w, "40 readings of %5g ps: mean %.4f bar, spread %.4f bar\n", each, s.Mean(), s.SD())
	}
	return d.CSV("times.csv", []string{"kind", "window_ps", "reading", "pressure_bar"}, rows, 6)
}

// speeds writes the part of the molecules in each step of the speed for three temperatures and the law of the flat box, and
// the part with more than some energies, at 298.15 and 308.15 K.
func speeds(d *out.Dir, w io.Writer, g model.Gas, _ float64, seed uint64) error {
	g = larger(g)
	const step, bins, looks = 0.05, 40, 250
	var rows, tail [][]float64
	levels := []float64{1, 2.5, 5, 7.5, 10, 12.5, 15}
	for k, T := range []float64{200, 300, 1000, 298.15, 308.15} {
		g.T = T
		b, err := g.Box(seed, 300+uint64(k))
		if err != nil {
			return err
		}
		count, over := make([]int, bins+1), make([]int, len(levels))
		for range looks {
			for _, v := range b.Speeds() {
				count[min(bins, int(v/step))]++
				for i, e := range levels {
					if g.Mass*v*v/2 > e {
						over[i]++
					}
				}
			}
			b.Warm(4)
		}
		all := float64(g.N * looks)
		if k < 3 {
			for i, n := range count[:bins] {
				lo := step * float64(i)
				rows = append(rows, []float64{T, round(lo, 3), round(lo+step, 3), float64(n) / all, model.Faster(lo, g.Mass, T) - model.Faster(lo+step, g.Mass, T)})
			}
			continue
		}
		for i, e := range levels {
			p := model.Above(e, T)
			tail = append(tail, []float64{T, e, float64(over[i]) / all, p})
			fmt.Fprintf(w, "%g K: the part with more than %4g kJ/mol is %.5f, and exp(-E/RT) is %.5f\n", T, e, float64(over[i])/all, p)
		}
	}
	if err := d.CSV("speeds.csv", []string{"T_K", "from_nm_ps", "to_nm_ps", "part", "law"}, rows, 5); err != nil {
		return err
	}
	return d.CSV("tail.csv", []string{"T_K", "E_kJ_mol", "part", "law"}, tail, 5)
}

// round keeps some decimals, so that a value near zero is the same on every machine.
func round(x float64, decimals int) float64 {
	p := math.Pow10(decimals)
	return math.Round(x*p)/p + 0
}
