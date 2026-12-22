// Command painted-ions lets ions go to and fro between a full solution and the outer layer of a crystal, and follows the
// painted ones (docs/plan/volumes/P2.md, Chapter 10). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/P2/painted-ions/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
	"github.com/tamnd/chemistry3-handbook/sims/chem/stat"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "painted-ions:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("painted-ions", flag.ContinueOnError)
	fs.SetOutput(w)
	b := model.Border{}
	fs.IntVar(&b.Water, "water", 100, "the ions in the water")
	fs.IntVar(&b.Layer, "layer", 300, "the ions in the outer layer of the crystal")
	fs.IntVar(&b.Painted, "painted", -1, "the painted ions, all in the water at the start; -1 for all ions of the water")
	fs.IntVar(&b.Swap, "swap", 10, "the ions that leave in each minute; as many come")
	minutes := fs.Int("minutes", 40, "how long, up to 10000")
	every := fs.Int("every", 5, "print a line after so many minutes")
	games := fs.Int("games", 1, "play so many games and print their mean and scatter, up to 10000")
	seed := fs.Uint64("seed", 1913, "the seed of the random numbers")
	dir := fs.String("out", "", "the output folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	if b.Painted == -1 {
		b.Painted = b.Water
	}
	if *minutes < 1 || *minutes > 10000 || *every < 1 || *games < 1 || *games > 10000 {
		return fmt.Errorf("want 1 to 10000 minutes, a line after 1 minute or more, and 1 to 10000 games")
	}
	if float64(*games)*float64(*minutes)*float64(b.Water+b.Layer) > 4e9 {
		return fmt.Errorf("that is too much to play; take fewer games, minutes or ions")
	}
	law, err := b.Law(*minutes)
	if err != nil {
		return err
	}
	wet, stayed := make([]stat.Sample, *minutes+1), make([]stat.Sample, *minutes+1)
	for i := range *games {
		g, err := model.New(b, *seed, uint64(i))
		if err != nil {
			return err
		}
		for {
			wet[g.Minute].Add(float64(g.Wet()))
			stayed[g.Minute].Add(float64(g.Stayed))
			if g.Minute == *minutes {
				break
			}
			g.Step()
		}
	}
	fmt.Fprintf(w, "%d ions in the water, %d in the layer, %d painted; in each minute %d leave and %d come\n", b.Water, b.Layer, b.Painted, b.Swap, b.Swap)
	last := wet[*minutes].Mean()
	if *games == 1 {
		fmt.Fprintln(w, "         painted ions               painted, in the     never out")
		fmt.Fprintln(w, "minute   in the water   in the layer   water, expected   of the water")
		for k := 0; k <= *minutes; k++ {
			if k%*every == 0 || k == *minutes {
				m := wet[k].Mean()
				fmt.Fprintf(w, "%6d%15.0f%15.0f%18.1f%15.0f\n", k, m, float64(b.Painted)-m, law[k].Mean, stayed[k].Mean())
			}
		}
		if layer := b.LayerFrom(last); layer > 0 {
			fmt.Fprintf(w, "If the marks are spread evenly now, the layer has about %.0f ions.\n", layer)
		}
	} else {
		fmt.Fprintf(w, "Painted ions in the water, in %d games\n", *games)
		fmt.Fprintln(w, "minute      mean   expected   scatter   expected")
		for k := 0; k <= *minutes; k++ {
			if k%*every == 0 || k == *minutes {
				fmt.Fprintf(w, "%6d%10.2f%11.2f%10.2f%11.2f\n", k, wet[k].Mean(), law[k].Mean, wet[k].SD(), math.Sqrt(law[k].Var))
			}
		}
	}
	if *dir == "" {
		return nil
	}
	rows := make([][]float64, *minutes+1)
	for k := range rows {
		rows[k] = []float64{float64(k), wet[k].Mean(), law[k].Mean, math.Sqrt(law[k].Var), stayed[k].Mean()}
	}
	d, err := out.New(*dir, strings.Replace("go run ./P2/painted-ions "+strings.Join(args, " "), *dir, "DIR", 1))
	if err != nil {
		return err
	}
	return d.CSV("marks.csv", []string{"minute", "painted_in_water", "expected", "scatter_expected", "never_out"}, rows, 6)
}
