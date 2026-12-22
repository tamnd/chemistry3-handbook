// Command crystallize dissolves a solid with some dirt in hot water, cools, filters and washes, again and again
// (docs/plan/volumes/F2.md, Chapter 7). README.md says what it models and what it writes. It computes on paper what a
// chemist would get. It is no recipe.
package main

import (
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/F2/crystallize/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "crystallize:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("crystallize", flag.ContinueOnError)
	fs.SetOutput(w)
	solid := fs.String("solid", "benzoic", "the solid: benzoic, salicylic, salt or sugar")
	mass := fs.Float64("mass", 2, "grams of the raw solid, with its dirt")
	dirt := fs.Float64("dirt", 0.1, "grams of the dirt in it")
	water := fs.Float64("water", 50, "grams of water in the first round")
	hot := fs.Float64("hot", 100, "the hot end, in °C")
	cold := fs.Float64("cold", 0, "the cold end, in °C")
	film := fs.Float64("film", 3, "grams of mother liquor that stay between the crystals in the first round")
	holds := fs.Float64("holds", 100, "grams of the dirt that 100 g of cold water hold")
	fits := fs.Float64("fits", 0, "how well the dirt fits into the crystals: 0 not at all, 1 as well as the product")
	rounds := fs.Int("rounds", 3, "how many times the solid is crystallized")
	washes := fs.Int("washes", 0, "how many times the crystals are washed in each round")
	wash := fs.Float64("wash", 10, "grams of cold water for one wash in the first round")
	dir := fs.String("out", "", "write the masses as CSV into this folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	curve, ok := model.Curves[*solid]
	switch {
	case !ok:
		return fmt.Errorf("no curve for %q: take benzoic, salicylic, salt or sugar", *solid)
	case !(*mass > 0 && *mass <= 1e6) || !(*dirt >= 0 && *dirt < *mass):
		return errors.New("the mass must be more than the dirt, and the dirt not less than 0")
	case !(*water > 0 && *water <= 1e9) || !(*film >= 0 && *film < *water):
		return errors.New("the water must be more than the film, and the film not less than 0")
	case !(*cold >= 0 && *cold <= *hot && *hot <= 100):
		return errors.New("the temperatures must be from 0 to 100, and the cold one not above the hot one")
	case !(*holds >= 0 && *holds <= 1000) || !(*fits >= 0 && *fits <= 100) || !(*wash >= 0 && *wash <= 1e9):
		return errors.New("-holds goes from 0 to 1000, -fits from 0 to 100, and -wash is not negative")
	case *rounds < 1 || *rounds > 50 || *washes < 0 || *washes > 50:
		return errors.New("-rounds goes from 1 to 50 and -washes from 0 to 50")
	}
	p := model.Plan{Curve: curve, Mass: *mass, Dirt: *dirt, Water: *water, Hot: *hot, Cold: *cold, Film: *film,
		Holds: *holds, Fits: *fits, Washes: *washes, Wash: *wash}
	product, bad, err := p.Run(*rounds)
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "%s: %g g with %g g of dirt in %g g of water, from %g to %g °C\n", *solid, *mass, *dirt, *water, *hot, *cold)
	fmt.Fprintf(w, "%-8s%14s%12s%12s%14s\n", "round", "product in g", "yield in %", "dirt in mg", "dirt in %")
	var rows [][]float64
	for i := range product {
		yield := 100 * product[i] / product[0]
		share := 0.0
		if all := product[i] + bad[i]; all > 0 {
			share = 100 * bad[i] / all
		}
		fmt.Fprintf(w, "%-8d%14.3f%12.1f%12.3g%14.3g\n", i, product[i], yield, 1000*bad[i], share)
		rows = append(rows, []float64{float64(i), product[i], yield, 1000 * bad[i], share})
	}
	fmt.Fprintln(w, "This is a sum with a solubility curve. It knows nothing of time, and it is no recipe.")
	if *dir == "" {
		return nil
	}
	d, err := out.New(*dir, strings.Replace("go run ./F2/crystallize "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("rounds.csv", []string{"round", "product_g", "yield_percent", "dirt_mg", "dirt_percent"}, rows, 6)
}
