// Command ph-solver finds the pH of a mix of weak acids, weak bases and strong ions, and the concentration of each
// species (docs/plan/volumes/P2.md, Chapter 8). README.md says what it models and what it writes.
package main

import (
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"strconv"
	"strings"

	"github.com/tamnd/chemistry3-handbook/sims/P2/ph-solver/model"
	"github.com/tamnd/chemistry3-handbook/sims/chem/out"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "ph-solver:", err)
		os.Exit(1)
	}
}

// numbers reads a list such as "2.15,7.21,12.34".
func numbers(s string) ([]float64, error) {
	var x []float64
	for _, w := range strings.Split(s, ",") {
		v, err := strconv.ParseFloat(strings.TrimSpace(w), 64)
		if err != nil || math.IsNaN(v) || math.IsInf(v, 0) {
			return nil, fmt.Errorf("%q is not a number", w)
		}
		x = append(x, v)
	}
	return x, nil
}

// acid reads "name:concentration:charge:pKa,pKa".
func acid(s string) (string, model.Family, error) {
	p := strings.Split(s, ":")
	bad := fmt.Errorf("-acid %q: want name:concentration:charge:pKa,pKa as ethanoic:0.10:0:4.76", s)
	if len(p) != 4 || p[0] == "" {
		return "", model.Family{}, bad
	}
	conc, err := strconv.ParseFloat(p[1], 64)
	if err != nil {
		return "", model.Family{}, bad
	}
	charge, err := strconv.Atoi(p[2])
	if err != nil {
		return "", model.Family{}, bad
	}
	pk, err := numbers(p[3])
	if err != nil {
		return "", model.Family{}, bad
	}
	return p[0], model.Family{Conc: conc, Charge: charge, PK: pk}, nil
}

// three reads "from,to,count".
func three(name, s string) (from, to float64, count int, err error) {
	x, err := numbers(s)
	if err != nil || len(x) != 3 || x[2] != math.Trunc(x[2]) || x[2] < 2 || x[2] > 10000 || x[0] >= x[1] {
		return 0, 0, 0, fmt.Errorf("-%s %q: want from,to,count", name, s)
	}
	return x[0], x[1], int(x[2]), nil
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("ph-solver", flag.ContinueOnError)
	fs.SetOutput(w)
	var names []string
	m := model.Mix{}
	fs.Func("acid", "name:concentration:charge:pKa,pKa, once for each acid or base; the charge is that of the form with the most protons", func(s string) error {
		name, f, err := acid(s)
		if err != nil {
			return err
		}
		names, m.Families = append(names, name), append(m.Families, f)
		return nil
	})
	fs.Float64Var(&m.Strong, "strong", 0, "the charge of the strong ions in mol/L: Na+ counts +1 and Cl- counts -1")
	fs.Float64Var(&m.Inert, "salt", 0, "a salt such as NaCl that is there too, in mol/L")
	fs.Float64Var(&m.PKw, "pkw", model.PKw, "pKw of water")
	fs.BoolVar(&m.Activity, "activity", false, "use activity coefficients of Debye and Hückel at 25 °C")
	dilute := fs.String("dilute", "", "from,to,count: the first acid in place of its concentration, in powers of ten, for dilution.csv")
	shares := fs.String("shares", "", "from,to,count: a range of the pH for shares.csv")
	dir := fs.String("out", "", "the output folder, for a file")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() > 0 {
		return fmt.Errorf("what is %q?", fs.Arg(0))
	}
	a, err := m.Solve()
	if err != nil {
		return err
	}
	fmt.Fprintf(w, "pH %.2f\n", a.PH)
	fmt.Fprintf(w, "%-24s %.3g mol/L\n%-24s %.3g mol/L\n", "H3O+", a.H, "OH-", a.OH)
	for k, f := range m.Families {
		for i, x := range a.Forms[k] {
			fmt.Fprintf(w, "%-24s %.3g mol/L\n", fmt.Sprintf("%s, charge %+d", names[k], f.Charge-i), x)
		}
	}
	if *dir == "" {
		if *dilute != "" || *shares != "" {
			return fmt.Errorf("give the output folder with -out")
		}
		return nil
	}
	if len(m.Families) == 0 || (*dilute == "") == (*shares == "") {
		return fmt.Errorf("a file needs an acid and one of -dilute and -shares")
	}
	command := "go run ./P2/ph-solver " + strings.Join(args, " ")
	command = strings.Replace(command, *dir, "DIR", 1)
	d, err := out.New(*dir, command)
	if err != nil {
		return err
	}
	var rows [][]float64
	if *shares != "" {
		from, to, n, err := three("shares", *shares)
		if err != nil {
			return err
		}
		head := []string{"pH"}
		for k, f := range m.Families {
			for i := range len(f.PK) + 1 {
				head = append(head, fmt.Sprintf("%s_%+d", names[k], f.Charge-i))
			}
		}
		for i := range n {
			ph := from + (to-from)*float64(i)/float64(n-1)
			row := []float64{ph}
			for _, f := range m.Families {
				row = append(row, f.Fractions(ph, 0)...)
			}
			rows = append(rows, row)
		}
		return d.CSV("shares.csv", head, rows, 8)
	}
	from, to, n, err := three("dilute", *dilute)
	if err != nil {
		return err
	}
	start := m.Families[0].Conc
	if !(from > 0 && start > 0) {
		return fmt.Errorf("the first acid and the range of -dilute must be above 0")
	}
	for i := range n {
		c := math.Pow(10, math.Log10(from)+(math.Log10(to)-math.Log10(from))*float64(i)/float64(n-1))
		x := m
		x.Families = append([]model.Family(nil), m.Families...)
		for k := range x.Families {
			x.Families[k].Conc *= c / start
		}
		x.Strong, x.Inert = m.Strong*c/start, m.Inert*c/start
		a, err := x.Solve()
		if err != nil {
			return err
		}
		f := x.Families[0]
		rows = append(rows, []float64{c, a.PH, 1 - a.Forms[0][0]/c, model.Short(f.PK[0], c)})
	}
	return d.CSV("dilution.csv", []string{"c_mol_per_L", "pH", "part_split", "pH_short_formula"}, rows, 8)
}
