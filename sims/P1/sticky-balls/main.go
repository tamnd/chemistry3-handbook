// Command sticky-balls plays atoms that push and pull each other in a box, and says what the two do to the law of the
// gases (docs/plan/volumes/P1.md, Chapters 13 and 14). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"strconv"
	"strings"
	"sync"

	"github.com/tamnd/chemistry3-handbook/sims/P1/sticky-balls/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "sticky-balls:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("sticky-balls", flag.ContinueOnError)
	fs.SetOutput(w)
	var v model.Valley
	fs.Float64Var(&v.Depth, "depth", model.Depth, "the depth of the valley between two atoms, kJ/mol")
	fs.Float64Var(&v.Bottom, "bottom", model.Bottom, "the distance at the lowest point of the valley, pm")
	room := fs.Float64("room", 0.5, "the room for a mole of atoms, L")
	list := fs.String("kelvin", "200,300,400,500,600,700", "the temperatures in K, with commas, up to 20")
	atoms := fs.Int("atoms", 108, "the atoms in the box, up to 1000")
	rounds := fs.Int("rounds", 4000, "the rounds that count; in each round every atom may move once")
	seed := fs.Uint64("seed", 1924, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	if err := v.Check(); err != nil {
		return err
	}
	if *rounds < 100 || float64(*rounds)*float64(*atoms)*float64(*atoms) > 1e10 {
		return fmt.Errorf("want 100 rounds or more, and no more than 1e10 for the rounds times the square of the atoms")
	}
	var kelvin []float64
	for _, s := range strings.Split(*list, ",") {
		t, err := strconv.ParseFloat(strings.TrimSpace(s), 64)
		if err != nil || len(kelvin) == 20 {
			return fmt.Errorf("want up to 20 temperatures with commas, as in -kelvin 300,400")
		}
		kelvin = append(kelvin, t)
	}
	each := *room / v.Cube()
	reading, errs := make([]model.Reading, len(kelvin)), make([]error, len(kelvin))
	var wg sync.WaitGroup
	for i, t := range kelvin {
		wg.Go(func() {
			b, err := model.New(*atoms, each, v.Heat(t), *seed, uint64(i))
			if err != nil {
				errs[i] = err
				return
			}
			b.Settle(max(500, *rounds/4))
			reading[i] = b.Read(*rounds)
		})
	}
	wg.Wait()
	for _, err := range errs {
		if err != nil {
			return err
		}
	}
	fmt.Fprintf(w, "%d atoms with a valley of %g kJ/mol at %g pm, %g L for a mole\n", *atoms, v.Depth, v.Bottom, *room)
	fmt.Fprintln(w, "          pressure in bar     pV/RT              the pushes  the pulls  pV/RT from")
	fmt.Fprintln(w, "    K     law      the box    the box            add         take away  pairs alone")
	rows := make([][]float64, len(kelvin))
	for i, t := range kelvin {
		r := reading[i]
		law := 10 * model.R * t / *room // 1 kJ/L is 10 bar
		p, q := model.Thin(v.Heat(t))
		pairs := 1 + (p-q)/each
		fmt.Fprintf(w, "%5g%8.1f%13.1f%11.3f +- %.3f%14.3f%11.3f%13.3f\n", t, law, law*r.Z, r.Z, r.ErrZ, r.Push, r.Pull, pairs)
		rows[i] = []float64{t, law, law * r.Z, r.Z, r.ErrZ, r.Push, r.Pull, pairs, r.Hold * v.Depth}
	}
	fmt.Fprintf(w, "In a thin gas of these atoms the pushes and the pulls cancel at %.0f K.\n", model.Cancel()*v.Depth/model.R)
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.Replace("go run ./P1/sticky-balls "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("pressure.csv", []string{"T_K", "law_bar", "box_bar", "z", "z_error", "pushes", "pulls", "z_pairs", "energy_kJ_mol"}, rows, 6)
}
