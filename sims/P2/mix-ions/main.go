// Command mix-ions pours two salt solutions together and says which solid falls out and which ions stay
// (docs/plan/volumes/P2.md, Chapter 2). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"os"
	"slices"

	"github.com/tamnd/chemistry3-handbook/sims/P2/mix-ions/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

// shown are the mixtures of the chapter that go into mixtures.json.
var shown = [][2]model.Pour{
	{{Salt: "CaCl2", Vol: 50, Conc: 0.1}, {Salt: "Na2CO3", Vol: 25, Conc: 0.1}},
	{{Salt: "Ba(OH)2", Vol: 50, Conc: 0.05}, {Salt: "MgSO4", Vol: 50, Conc: 0.05}},
	{{Salt: "KCl", Vol: 50, Conc: 0.1}, {Salt: "NaNO3", Vol: 50, Conc: 0.1}},
}

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "mix-ions:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("mix-ions", flag.ContinueOnError)
	fs.SetOutput(w)
	a, b := shown[0][0], shown[0][1]
	fs.StringVar(&a.Salt, "a", a.Salt, "the salt in the first bottle")
	fs.Float64Var(&a.Vol, "va", a.Vol, "its volume in mL")
	fs.Float64Var(&a.Conc, "ca", a.Conc, "its concentration in mol/L")
	fs.StringVar(&b.Salt, "b", b.Salt, "the salt in the second bottle")
	fs.Float64Var(&b.Vol, "vb", b.Vol, "its volume in mL")
	fs.Float64Var(&b.Conc, "cb", b.Conc, "its concentration in mol/L")
	solid := fs.String("solid", "CaCO3", "the solid that -ksp changes")
	k := fs.Float64("ksp", 0, "another solubility product for this solid, 0 for the table")
	dir := fs.String("out", "", "write the files of the chapter into this folder")
	if err := fs.Parse(args); err != nil {
		return err
	}
	ksp := map[string]float64{}
	if *k != 0 {
		ksp[*solid] = *k
	}
	r, err := model.Mix(a, b, ksp)
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "%g mL of %g mol/L %s and %g mL of %g mol/L %s\n", a.Vol, a.Conc, a.Salt, b.Vol, b.Conc, b.Salt)
	if len(r.Solids) == 0 {
		fmt.Fprintln(w, "  no solid")
	}
	for _, s := range r.Solids {
		fmt.Fprintf(w, "  solid %s: %.4g g, limited by %s\n", s.Name, s.Mass, s.Limiting)
	}
	var ions []string
	for ion := range r.Left {
		ions = append(ions, ion)
	}
	slices.Sort(ions)
	for _, ion := range ions {
		fmt.Fprintf(w, "  %s: %.4g mmol left of %.4g, %.3g mol/L\n", ion, r.Left[ion], r.Before[ion], r.Left[ion]/r.Vol)
	}
	if *dir == "" {
		return nil
	}
	return write(*dir)
}

// write makes the files of the chapter. They do not depend on the flags.
func write(dir string) error {
	d, err := out.New(dir, "go run ./P2/mix-ions -out DIR")
	if err != nil {
		return err
	}
	var all []model.Result
	for _, m := range shown {
		r, err := model.Mix(m[0], m[1], nil)
		if err != nil {
			return err
		}
		all = append(all, r)
	}
	if err := d.JSON("mixtures.json", map[string]any{"mixtures": all}); err != nil {
		return err
	}
	// Always 75 mL together, 0.1 mol/L each: from all carbonate to all calcium in steps of 0.5 mL.
	var rows [][]float64
	for i := range 151 {
		v := float64(i) / 2
		r, err := model.Mix(model.Pour{Salt: "CaCl2", Vol: v, Conc: 0.1}, model.Pour{Salt: "Na2CO3", Vol: 75 - v, Conc: 0.1}, nil)
		if err != nil {
			return err
		}
		g := 0.0
		for _, s := range r.Solids {
			g += s.Mass
		}
		rows = append(rows, []float64{v, g, r.Left["Ca^2+"] / r.Vol, r.Left["CO3^2-"] / r.Vol})
	}
	return d.CSV("split.csv", []string{"v_calcium_mL", "chalk_g", "calcium_mol_per_L", "carbonate_mol_per_L"}, rows, 8)
}
